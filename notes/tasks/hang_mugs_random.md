# hang_mugs_random

## Task card

Instruction: Hang all the mugs on the mug rack.

Description: There are three mugs and one mug rack. The robot needs to pick up each mug and hang all of them on the rack.

Demo data source: Teleop / Random eval-only

| Score | Condition |
|---|---|
| 0 | No mug is hung on the mug rack. |
| 15 | Any one mug is hung on the mug rack and the gripper is open. |
| 40 | Any two mugs are hung on the mug rack. |
| 100 | All three mugs are hung on the rack and the robot returns to origin. |

## Throughout

- The rack is a post on a round base with three pairs of hooks: a lower and an upper pair pointing to the robot's left and right, and a middle pair pointing toward and away from the robot. Hang mugs only on the four hooks pointing left and right; leave the middle pair empty.
- A hung mug lies on its side below its hook, hanging by its handle with the hook running through the handle, its opening toward the robot.
- Each arm takes the mugs standing on its own half of the table and hangs them on the hooks pointing to its own side: the right arm on the two right-pointing hooks, the left arm on the two left-pointing ones. A mug near the middle may go to either arm. On each side, the lower hook first, then the upper one.
- Turning a held mug: `robo.move(arm, rpy=[r, p, y], relative=True)` turns the hand by those angles about the world axes, on top of its present orientation (R_new = R(rpy)·R_now, R(rpy) = Rz(yaw)·Ry(pitch)·Rx(roll)); the mug turns with it about the TCP. A point fixed to the mug at offset d from the TCP (world) is at R(rpy)·d from the TCP after such a turn.
- Steps: about 150-200 a mug; home() at the end about 40. Two mugs hung with both grippers open already score.
- Other objects stand on the table: leave them in place and carry the mugs above them; locate each mug by its colour and kind words (e.g. "pink mug", "white teacup") with hint= a head pixel on it, since other objects can look alike.
- A dropped mug is not lost: find it and measure it again. Standing upright: hang it again as below. Lying on its side: stand it up first (grip the wall at its opening, lift, turn the hand so the bottom faces down, set it down upright), then hang it.

## Subgoals

### S1 Measure the hooks and the mugs
Done when: you have the tip and the root of each of the four side hooks in 3-D, and every mug measured in two views with its handle's direction.
How:
- Raise both arms to the look pose: `robo.move_both(left={"xyz": [-0.30, -0.21, 1.10], "rpy": [30, 0, 0]}, right={"xyz": [0.30, -0.21, 1.10], "rpy": [30, 0, 0]})`. Each wrist camera then looks down on its half of the table.
- The rack: locate its post and base by their look ("wooden mug rack", "mug tree", "wooden stand"), two views.
- Each side hook: in a wrist camera that sees it (look_at the hook's middle with the arm on its side when needed), take a pixel on its tip and one where it leaves the post, and `robo.point_at(camera, u, v)`; use only "triangulated" results. Two hooks of a pair are alike: the same length and rise on either side of the post. Check each pair: tips about the same height, roots on the post. Keep tip and root of each; k = unit(tip - root) is the way the hook points.
- Each mug: `robo.locate("<colour> mug", hint=[u, v])` until quality.height_source is "measured". Its handle: a head-image pixel on the outer edge of the handle, halfway up; `robo.point_at("head", u, v, z=(top_z + bottom_z) / 2)` gives a point on it; u_h = the unit horizontal direction from the mug's centre to that point, φ = its angle from +x in degrees.

### S2 Grip a mug
Done when: the hand holds the mug by its rim wall, lifted 4 cm.
How:
- The grip point: on the rim a quarter turn from the handle, at angle φ - 90° from the centre for a right-pointing hook and φ + 90° for a left-pointing one (after the turns in S3 the hand is then on the hook's tip side, away from the post), 3 cm down the wall (45% of the height for a mug lower than 7 cm), TCP on the wall: centre + radius·(direction), z = top_z - 0.03.
- Pointing straight down, the fingers closing across the wall (radially): rpy [0, 0, a] with a the grip point's angle. Open; come 6 cm above, straight down (path="line", speed 1.0), close: one finger inside, one outside. Gap in status near 0: missed: open, rise, measure the mug again, retry.
- Lift 4 cm slowly (path="line", speed 0.6). Before turning, note d_h = the handle point (its outer edge, centre + (radius + 2.6 cm)·u_h at half height) minus the TCP, and d_c = the mug's centre minus the TCP.

### S3 Hang it
Done when: the mug hangs on the hook, the hand open and backed out.
How:
- Rise to about the hook's height + 10 cm, clear of everything. Turn the mug so the handle points away from the robot: `robo.move(arm, rpy=[0, 0, 90 - φ], relative=True)`; then lay it on its side with its opening toward the robot and the handle on top: `robo.move(arm, rpy=[90, 0, 0], relative=True)`. Apply the same two turns to d_h and d_c (R = Rx(90°)·Rz(90° - φ)).
- Handle targets (s = the hook's horizontal direction, unit(k_x, k_y, 0)): stage = tip + 0.04·k + 0.02·up + 0.06·s (out beyond the tip); pre = tip + 0.04·k + 0.02·up; in = the hook's middle (tip + 0.5·(root - tip)) + 0.02·up. Send the TCP to each target minus R·d_h: stage (speed 1.5), pre (path="line", speed 1.5), in (path="line", speed 0.5): the handle slides on along the hook.
- Lower 1 cm (path="line", speed 0.5), open fully, then back out along the mug's axis toward the robot 5 cm (path="line", speed 1.0) and a little down, and rest the hand on its own side (x ±0.38, y -0.20, z 0.95, pointing down).
- Check in the head image: the mug hangs below the hook, still where it was let go. Fallen: see Throughout.
Watch for:
- A move refused (unreachable): try the upper hook on that side, or the other arm on its free hook.
- Third mug: hang it only with about 180 steps left or more.

### S4 Finish
- Both grippers fully open, hands lifted clear of the mugs, then `robo.home()`. Three mugs hung count fully only with both arms back at the start pose.
- If the episode has not ended after home(), call robo.done().

## Done checklist

All items are needed for the full score.

- C1 All three mugs hang on the mug rack by their handles, clear of the table, hanging still.
- C2 Each mug hangs on one of the four hooks pointing to the left or right, that hook running through its handle; none hangs on a hook pointing toward or away from the robot.
- C3 Both grippers are open.
- C4 Both arms are back at the start pose.
