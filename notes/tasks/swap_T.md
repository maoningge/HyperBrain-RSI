# swap_T

## Task card

Instruction: Pick up the two T-shaped blocks, swap their positions, and place them back with the correct orientations.

Description: There are two T-shaped blocks on the table. The robot needs to grasp them with both hands, swap their positions, and place them back so that each block matches the original pose of the other one, including both position and orientation. This is a memory-based task.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | The two T blocks are not swapped with the required pose accuracy. |
| 100 | The two T-shaped blocks swap their original xy positions, their orientations match the swapped targets, and the robot returns to origin. |

## Throughout

- The two T's have different colours; note which colour starts on the left and which on the right, and keep the start image.
- Each T must end where the other one started, lying flat with its stem pointing the way the other's stem pointed; place and turn must both be exact, and a T slightly off in either does not count.
- The targets are the two start poses: measure them before touching anything, and keep them even if a T is bumped later.
- The swap itself is one call: swap_pair (`from tools.swap_T.swap_pair import swap_pair`). It moves both arms in an order where they do not block each other, with grips and turns that keep the wrists inside their range. Do not make the swap by hand unless swap_pair stops.
- Steps are tight: measuring, swap_pair and the return home take about 300–380 steps, which leaves room for one small fix at most.
- Open a gripper on a T only at the grip height with the TCP over the target centre; a T let go from a few cm higher shifts and turns as it lands.

## Subgoals

### S1 Measure both T's
Done when: for each T you have its start centre, its bar yaw and its stem direction as a full angle, and the left T's turn.
How:
- locate("<colour> T-shaped block") for each T in the head image; a rough centre (approx_xy) is enough here.
- One move_both: each gripper pointing down (rpy [0, 0, 0]), about 15 cm above the T's, over a point about 10 cm out to its own side of its T's rough centre (the T stays in the wrist view from there, and swap_pair starts from there); obs() and locate both again: these wrist-view measurements are the ones to use.
- centre_xyz is the T's centre; yaw_deg is the bar's long axis, known only up to a half turn.
- The stem's side: point_at the pixel at the stem's free end; the stem direction is yaw_deg + 90 or yaw_deg − 90, whichever points from the centre toward that point.
- Read each stem's side in the head image and again in that arm's wrist image; only when both agree is it settled. A stem read the wrong way puts that T half a turn off.
- The left T's turn: the angle from its own stem direction to the right T's stem direction, wrapped into −180°..180° (counter-clockwise positive).
Watch for:
- locate from the head image needs a second view → move above the T at approx_xy as above and locate again there; do not spend steps on look_at.
- Stem side unclear in the head image → read it in that arm's wrist image from above.

### S2 Swap
Done when: swap_pair returned ok: each T lies on the other's start spot, both grippers open a few cm above them.
How:
- swap_pair(robo, left T's [x, y], left T's yaw_deg, right T's [x, y], right T's yaw_deg, the left T's turn, left_name=, right_name=), the names being the words that found each T with locate (e.g. "red T-shaped block"): it measures each T once more from straight above before gripping it and combines that with your measurement.
Watch for:
- ok False → error message says where it stopped; status() and obs() show what each gripper holds. Finish by hand: one arm low over the T's at a time while the other waits at its start x, y a little above the table; grip_turn (`from tools.swap_T.grip_turn import grip_turn`) gives a grip yaw, turn and release yaw that keep the wrist inside its range; path "line" for every move with a T in hand.

### S3 Check, then finish
- locate both T's (free): each centre should sit on the other's start centre and each stem should point the other's start direction; compare with the start image.
- One T off in place or turn, and steps left for a fix and the return home → grip it again the same way, lift it a little, correct its place and turn, set it down, and check again.
- Both grippers at least 5 cm clear of the T's (swap_pair leaves them so), then home(): home does not check collisions, and a gripper still near a T drags it along.

## Done checklist

All items are needed for the full score.

- C1 The T that started on the left lies where the right T started, its stem pointing the way the right T's stem pointed.
- C2 The T that started on the right lies where the left T started, its stem pointing the way the left T's stem pointed.
- C3 Both T's lie flat on the table with the same face up as at the start.
- C4 Both arms are back at the start pose.
