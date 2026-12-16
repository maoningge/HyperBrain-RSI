"""What physically happened in an episode, from the development truth log (truth.npz, trajectory.npz) and
the robo calls (events.jsonl): the evidence the optimizer needs to find a failure's cause.

A gripper closing holds the nearest object if its centre is within HOLD_M of the TCP, until the gripper
opens (or home()); for every robo call that moved the robot (step_after > step_before):
- carried: a held object that moved at least CARRY_MIN; its largest tilt from upright and its turn since
  the grasp (a bowl held by the rim swings down as it is lifted);
- disturbed: it moved or turned more than the noise floor (MOVE_M, TURN_DEG) without being carried;
  role "acted_on" when a gripper came within ACT_M of it (grasped, pushed, released: often intended),
  "collateral" otherwise (swept by an arm link or by what an arm held); placed_before when it had been
  carried and set down earlier (a placed piece knocked out of place);
- tipped: its tilt from upright went past TIP_DEG; off_table: it ended below the table top;
- dropped: a held object that left the gripper (centre beyond HOLD_M) without the gripper opening.
Action profile: each grasp (gripper closing) with the gripper's yaw against the nearest object's,
whether the object was then carried, each carry with its arm, speed, lowest TCP z and largest tilt.
Tool use: calls of the task's own tools in the executor's code.

Thresholds: MOVE_M and TURN_DEG are > 20x the drift of objects no TCP came within 0.3 m of (at most
0.4 mm and 0.06 deg in the 2026-10-28 baselines of stack_bowls, press_by_number, make_kong, build_tower).
"""
import json
import math
import re
from pathlib import Path

import numpy as np

TABLE_Z = 0.765
MOVE_M = 0.01        # displacement of an object nobody carries that counts as disturbed
TURN_DEG = 8.0       # rotation of such an object that counts as disturbed
TIP_DEG = 45.0
CARRY_MIN = 0.02     # the gripper must have moved this much
ACT_M = 0.06         # a gripper this close to an object acts on it
HOLD_M = 0.15        # a closed gripper holds the nearest object whose centre is this close to its TCP
SETTLE_STEPS = 3     # the scene settles in the first steps: no events there
IGNORE = re.compile(r"camera|stand|table", re.I)


def _rows(steps, s):
    return int(min(np.searchsorted(steps, s, side="left"), len(steps) - 1))


def _tilt(q):
    w, x, y, z = (float(v) for v in q)
    n = math.sqrt(w * w + x * x + y * y + z * z) or 1.0
    x, y = x / n, y / n
    return math.degrees(math.acos(max(-1.0, min(1.0, 1 - 2 * (x * x + y * y)))))


def _turn(q1, q2):
    a, b = np.asarray(q1, float), np.asarray(q2, float)
    a, b = a / (np.linalg.norm(a) or 1), b / (np.linalg.norm(b) or 1)
    return math.degrees(2 * math.acos(min(1.0, abs(float(np.dot(a, b))))))


def _yaw(q):
    w, x, y, z = (float(v) for v in q)
    return math.degrees(math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z)))


def _value(x):
    if isinstance(x, str):
        try:
            return json.loads(x)
        except ValueError:
            try:
                import ast
                return ast.literal_eval(x)
            except (ValueError, SyntaxError):
                return x
    return x


def load(run_dir):
    d = Path(run_dir)
    if not (d / "truth.npz").exists() or not (d / "trajectory.npz").exists():
        return None
    z, t = np.load(d / "truth.npz", allow_pickle=True), np.load(d / "trajectory.npz", allow_pickle=True)
    calls, code = [], []
    if (d / "events.jsonl").exists():
        for line in open(d / "events.jsonl"):
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("kind") == "call":
                calls.append(e)
            elif e.get("kind") == "exec":
                code.append(e.get("code") or "")
    return {"steps": z["step"], "poses": z["poses"], "labels": [str(x) for x in z["labels"]],
            "tsteps": t["step"], "ee": {a: tcp(t[f"state_{a}_ee_pose"]) for a in ("left", "right")},
            "calls": calls, "code": code}


TCP_OFFSET = 0.15  # the grasp point lies this far along the wrist flange's x axis (robo/client.py's TCP)


def tcp(flange):
    """TCP positions from flange poses (x, y, z, qw, qx, qy, qz); checked against the move results."""
    w, x, y, z = (flange[:, k] for k in range(3, 7))
    axis = np.stack([1 - 2 * (y * y + z * z), 2 * (x * y + z * w), 2 * (x * z - y * w)], axis=1)
    return flange[:, :3] + TCP_OFFSET * axis


def analyse(run_dir, task):
    """{"events", "grasps", "carries", "tools"} of one episode, or None without the truth log."""
    L = load(run_dir)
    if L is None:
        return None
    steps, poses, labels = L["steps"], L["poses"], L["labels"]
    objs = [i for i, name in enumerate(labels) if not IGNORE.search(name)]
    tcp_at = lambda arm, s: L["ee"][arm][_rows(L["tsteps"], s)]
    dist = lambda i, arm, s: float(np.linalg.norm(poses[_rows(steps, s), i, :3] - tcp_at(arm, s)))
    events, grasps, carries = [], [], []
    held, grip_q, placed = {}, {}, set()   # arm -> object held; object -> orientation at the grasp; set down
    last_tcp = {"left": None, "right": None}
    for n, c in enumerate(L["calls"]):
        fn, args, kwargs = c.get("fn"), _value(c.get("args")) or [], _value(c.get("kwargs")) or {}
        result = _value(c.get("result")) if isinstance(c.get("result"), str) else c.get("result")
        arm = args[0] if args and args[0] in ("left", "right", "both") else kwargs.get("arm")
        hands = ("left", "right") if arm == "both" else (arm,)  # gripper("both", v) moves both grippers
        if isinstance(result, dict) and isinstance(result.get("tcp"), dict) and arm in last_tcp:
            last_tcp[arm] = result["tcp"]
        s0, s1 = int(c.get("step_before") or 0), int(c.get("step_after") or 0)
        where = {"step": s0, "call": n, "fn": fn, "arm": arm, "subgoal": c.get("subgoal")}
        opening = [a for a in ("left", "right") if (fn == "gripper" and a in hands and len(args) > 1
                                                     and float(args[1]) >= 0.5) or fn == "home"]
        for a in opening:  # what it held is set down
            if a in held:
                placed.add(held.pop(a))
        for hand in (hands if fn == "gripper" and arm and len(args) > 1 and float(args[1]) < 0.5 else ()):
            near = min(objs, key=lambda i: dist(i, hand, s1), default=None)
            d = dist(near, hand, s1) if near is not None else None
            r1 = _rows(steps, s1)
            grasps.append({**where, "arm": hand, "object": labels[near] if near is not None else None,
                           "gripper_yaw": ((last_tcp.get(hand) or {}).get("rpy") or [None] * 3)[2],
                           "object_yaw": round(_yaw(poses[r1, near, 3:]), 1) if near is not None else None,
                           "distance_m": round(d, 3) if d is not None else None, "carried_next": False})
            if near is not None and d < HOLD_M:
                held[hand], grip_q[near] = near, poses[r1, near, 3:]
                placed.discard(near)
        if s1 <= s0 or s0 < SETTLE_STEPS:
            continue
        r0, r1 = _rows(steps, s0), _rows(steps, s1)
        carried = set()
        for a, i in list(held.items()):
            seg = poses[r0:r1 + 1, i]
            if dist(i, a, s1) > HOLD_M:  # it left the gripper without the gripper opening
                events.append({**where, "kind": "dropped", "object": labels[i], "from_arm": a,
                               "moved_m": round(float(np.linalg.norm(poses[r1, i, :3] - poses[r0, i, :3])), 3),
                               "role": "acted_on", "placed_before": False})
                held.pop(a)
                continue
            carried.add(i)
            moved = float(np.linalg.norm(poses[r1, i, :3] - poses[r0, i, :3]))
            if moved >= CARRY_MIN:
                carries.append({**where, "arm": a, "object": labels[i], "speed": kwargs.get("speed"),
                                "path": kwargs.get("path"), "moved_m": round(moved, 3),
                                "max_tilt_deg": round(max(_tilt(q) for q in seg[:, 3:]), 1),
                                "turned_since_grasp_deg": round(max(_turn(grip_q[i], q) for q in seg[:, 3:]), 1),
                                "lowest_z": round(float(seg[:, 2].min()), 3)})
                for g in grasps:
                    if g["object"] == labels[i] and g["arm"] == a:
                        g["carried_next"] = True
        t0, t1 = _rows(L["tsteps"], s0), _rows(L["tsteps"], s1)
        for i in objs:
            if i in carried:
                continue
            disp = poses[r1, i, :3] - poses[r0, i, :3]
            move, turn = float(np.linalg.norm(disp)), _turn(poses[r0, i, 3:], poses[r1, i, 3:])
            if move <= MOVE_M and turn <= TURN_DEG and poses[r1, i, 2] >= TABLE_Z - 0.03:
                continue
            near = {a: float(np.min(np.linalg.norm(L["ee"][a][t0:t1 + 1] - poses[r0, i, :3], axis=1)))
                    for a in ("left", "right")}
            nearest = min(near, key=near.get)
            base = {**where, "object": labels[i], "moved_m": round(move, 3), "turned_deg": round(turn, 1),
                    "nearest_gripper": nearest, "gripper_distance_m": round(near[nearest], 3),
                    "role": "acted_on" if near[nearest] < ACT_M else "collateral", "placed_before": i in placed}
            tilt0, tilt1 = _tilt(poses[r0, i, 3:]), _tilt(poses[r1, i, 3:])
            if poses[r1, i, 2] < TABLE_Z - 0.03 <= poses[r0, i, 2]:
                events.append({**base, "kind": "off_table"})
            elif tilt0 <= TIP_DEG < tilt1:
                events.append({**base, "kind": "tipped", "tilt_deg": round(tilt1, 1)})
            else:
                events.append({**base, "kind": "disturbed"})
    names = set()
    for code in L["code"]:
        names |= set(re.findall(rf"(?:tools\.)?{task}\.(\w+)\(", code))
        for m in re.findall(rf"from[ \t]+(?:tools\.)?{task}(?:\.\w+)?[ \t]+import[ \t]+\(?([\w, \t]+)\)?", code):
            names |= {x.strip() for x in m.split(",") if x.strip()}
    tools = {name: sum(len(re.findall(rf"\b{name}\(", code)) for code in L["code"]) for name in sorted(names)}
    return {"events": events, "grasps": grasps, "carries": carries, "tools": tools}


def drift(run_dirs, far=0.2):
    """Noise floor for the thresholds: largest move (m) and turn (deg) over a motion call of objects no
    gripper came within `far` of, over the given episodes."""
    moves, turns = [], []
    for d in run_dirs:
        L = load(d)
        if L is None:
            continue
        for c in L["calls"]:
            s0, s1 = int(c.get("step_before") or 0), int(c.get("step_after") or 0)
            if s1 <= s0:
                continue
            r0, r1 = _rows(L["steps"], s0), _rows(L["steps"], s1)
            t0, t1 = _rows(L["tsteps"], s0), _rows(L["tsteps"], s1)
            for i, name in enumerate(L["labels"]):
                if IGNORE.search(name):
                    continue
                p = L["poses"][r0, i, :3]
                if min(float(np.min(np.linalg.norm(L["ee"][a][t0:t1 + 1] - p, axis=1))) for a in ("left", "right")) < far:
                    continue
                moves.append(float(np.linalg.norm(L["poses"][r1, i, :3] - p)))
                turns.append(_turn(L["poses"][r0, i, 3:], L["poses"][r1, i, 3:]))
    return {"n": len(moves), "move_max_m": max(moves, default=0.0), "move_p99_m": float(np.percentile(moves, 99)) if moves else 0.0,
            "turn_max_deg": max(turns, default=0.0), "turn_p99_deg": float(np.percentile(turns, 99)) if turns else 0.0}
