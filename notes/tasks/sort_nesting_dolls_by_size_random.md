# sort_nesting_dolls_by_size_random

## Task card

Instruction: Arrange the five nesting dolls in a row from left to right, from smallest to largest.

Description: There are five nesting dolls of different sizes on the table. The robot needs to sort them by size and arrange them in a straight row from left to right, from smallest to largest.

Demo data source: DateGen / Random eval-only

| Score | Condition |
|---|---|
| 0 | The dolls are not arranged in the required size order. |
| 100 | All five nesting dolls stand in a one horizontal straight row, are ordered from left to right from smallest to largest, and the robot returns to origin. |

## Throughout

- The five dolls are one figure in five sizes; the figure changes between layouts (a painted matryoshka, a yellow duck or another). Each doll stays whole and is only moved.
- Left and right are as seen from the robot: the left arm is on the left.
- Rank the dolls by measured size: height_m x length_m x width_m. Height alone can swap two neighbours; in the head camera a doll nearer the robot looks bigger, so compare measured sizes, not image sizes.
- The row is one straight line running left to right (constant y), parallel to the line between the two arm bases, a little farther from the robot than the grippers' start positions. On it lie five evenly spaced spots, numbered 1 to 5 from the left: spot 3 centred between the arms, spots 1 and 5 nearly straight ahead of the left and right arm bases, a little toward the middle. Doll k (1 = smallest) goes on spot k; fill them smallest first.
- Each arm places on its own side: the left arm on spots 1 and 2, the right arm on spots 4 and 5; spot 3 by the arm on its doll's half. A doll on the other arm's half is first set down standing at the hand-off spot (on the table below the point midway between the two grippers' start positions, between spot 3 and the robot) and the other arm takes it from there. Never hand a doll over in the air.
- Move one arm at a time; the other waits high above its start pose, never at the start pose itself: a doll can stand right under it.
- A doll that tips in the fingers falls when it is set down: check how it hangs after the first short lift, and put it back and grip again deeper when it hangs crooked.
- A knocked-over doll is not lost: measure it again, stand it up and go on.
- Clutter (cups, bottles and other objects) can stand on the spots or the hand-off spot. Where the row lies on the table is not scored, only that it is one straight left-right line in order: when an object stands on a spot, shift all five spots and the hand-off spot together, along the row or nearer to or farther from the robot, to a free strip both arms reach, instead of moving the object. Count clutter standing between a doll and its target when you choose the carry height.
- Steps: about 110-140 a doll, 50 more when it is gripped again; home() at the end.

## Subgoals

Do S1 once, then S2 (when needed) and S3 for each doll in order of size, smallest first.

### S1 Rank the dolls
Done when: you know where each doll stands, its size rank, its spot and the arm that places it.
How:
- First raise both arms to the look pose: `robo.move_both(left={"xyz": [-0.30, -0.21, 1.10], "rpy": [30, 0, 0]}, right={"xyz": [0.30, -0.21, 1.10], "rpy": [30, 0, 0]})`. Each wrist camera then looks down on its half of the table, so locate measures the dolls in two views.
- Locate all five dolls (by their look, hint= a head pixel on each). One that still answers needs_second_view: `robo.look_at(point=[approx_xy[0], approx_xy[1], 0.80], arm=<the arm on its side>)`, then locate it again with the same hint.
- Number them 1 (smallest) to 5 by height_m x length_m x width_m and keep each locate result.
- Order the work to need as few hand-offs as possible.

### S2 Move one doll (used for every move: to its spot, or to the hand-off spot)
Done when: the doll stands upright with its centre on the target and the hand has let go above it.
How:
- Open the gripper. Grip pointing down, tipped forward and turned a little: rpy [30, 0, -20] (the right arm taking a doll at the hand-off spot: [30, 0, 20]).
- Come 6 cm above the doll's centre, then straight down (path="line", speed 0.6) until the TCP is 35% of the doll's measured height below its top (top_z - 0.35 x height_m, at least 1.5 cm and at most 4.5 cm below the top), at its centre. Close; read the gap in status (near 0: missed: open, rise, locate again, retry).
- Lift 2 cm (path="line", speed 0.6) and locate the doll again: its centre moved sideways more than 15% of its height (at least 8 mm) means it hangs tipped. Then lower it back to where it stood, open, rise, and grip again 1 cm deeper.
- Carry it at speed 0.3 with its bottom 3 cm above the highest top_z of anything standing between it and the target (other dolls, objects), keeping the offset between the TCP and the doll's centre so its centre comes over the target.
- Set it down by going straight down slowly (path="line", speed 0.3) to the height it was gripped at (its bottom back on the table). A way down that stops short (off_target) rests on something beside the target: a doll let go there falls; carry it back to where it was, set it down, and clear the target first.
- Open fully, rise straight up 6 cm, and locate the doll again: upright (its fit is not longer than when it stood) and its centre within about 1 cm of the target across the row (y).

### S3 Place each doll on its spot
How:
- With the arm on its side, do S2 with target = its spot (for a doll on the other arm's half: first S2 with the arm on its half to the hand-off spot, then S2 with the other arm from there to the spot).
- Return the arm high above its start pose before the other arm moves.
Watch for:
- The doll knocked over or left leaning: grip it as it lies (pointing down, fingers across its narrow part, at its middle), stand it up where it belongs.
- Set down off the line or touching a neighbour: grip it again and re-place it.
- An object stands on a spot or on the hand-off spot: shift the whole row to a free strip rather than moving the object.

### S4 Check and finish
- In the head camera: the heights grow from left to right, and no doll stands nearer to or farther from the robot than the others; fix one out of line or out of order with S2.
- Open both grippers fully, lift both hands clear, then `robo.home()`.

## Done checklist

All items are needed for the full score.

- C1 All five dolls stand upright on the table.
- C2 The five dolls stand on one straight left-right line, parallel to the line between the two arm bases.
- C3 From left to right the dolls go from smallest to largest, each doll to the left of the next larger one.
- C4 Both arms are back at the start pose.
