"""Key frames of a failed episode: the steps worth looking at (from outer/events.py) and the camera frame
each one maps to; Remote.extract_frames cuts them out of the episode's videos on the server.

- key_steps(world): up to `limit` events of analyse(), most telling first: tipped / off_table / dropped,
  then collateral disturbances of a piece placed before, then other collateral ones; one per step.
- frame_index(run_dir, step): the video frame of the first truth row at or after step (devlog writes a
  video frame only on rows with obs_row).
- frame_name(step, cam): where the frame lands, relative to the episode directory.
"""
from pathlib import Path

VIDEO_FPS = 25  # devlog.py writes the videos at this rate
SEVERE = ("tipped", "off_table", "dropped")


def _rank(e):
    if e.get("kind") in SEVERE:
        return 0
    if e.get("role") == "collateral" and e.get("placed_before"):
        return 1
    if e.get("role") == "collateral":
        return 2
    return None


def _why(e):
    tags = [e["role"]] if e.get("role") else []
    if e.get("placed_before"):
        tags.append("placed before")
    return f"{e.get('object')} {e.get('kind')}" + (f" ({', '.join(tags)})" if tags else "")


def key_steps(world, limit=4):
    """[(step, why, arm)] of the most telling events of analyse()'s result, at most one per step."""
    events = (world or {}).get("events") or []
    ranked = sorted((r, n, e) for n, e in enumerate(events) if (r := _rank(e)) is not None)
    out, seen = [], set()
    for _, _, e in ranked:
        step = int(e.get("step") or 0)
        if step in seen:
            continue
        seen.add(step)
        out.append((step, _why(e), e.get("nearest_gripper") or e.get("from_arm")))
        if len(out) >= limit:
            break
    return out


def frame_index(run_dir, step):
    """Video frame index of the first truth row whose step is >= step (the last row past the end)."""
    import numpy as np  # here, so that outer/remote.py can import this module without numpy
    z = np.load(Path(run_dir) / "truth.npz", allow_pickle=True)
    steps = z["step"]
    row = int(min(np.searchsorted(steps, step, side="left"), len(steps) - 1))
    if "obs_row" not in z:
        return row
    return max(0, int(np.count_nonzero(z["obs_row"][:row + 1])) - 1)


def frame_name(step, cam):
    return f"frames/step{step}_{cam}.jpg"
