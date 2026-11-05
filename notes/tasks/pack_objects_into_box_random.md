# pack_objects_into_box_random

## Task card

Instruction: Place all the objects into the box with their front sides facing left.

Description: There are several objects on the table and a box. The robot needs to pick up all the objects, place them into the box, and ensure that each object is oriented with its front side facing left.

Demo data source: Teleop / Random eval-only

| Score | Condition |
|---|---|
| 0 | No object is placed correctly into the box. |
| 10 | Any one object is inside the box with its front side facing left, the box is aligned, and the gripper is open. |
| 25 | Any two objects are placed correctly into the box. |
| 50 | Any three objects are placed correctly into the box. |
| 100 | All four objects are placed in the aligned box with correct facing direction, and the robot returns to origin. |

## Throughout

- The four objects are a toy car, an electric toothbrush, a hammer and a shoe; their front ends are the car's nose, the toothbrush's head (bristle end), the hammer's head and the shoe's toe.
- Every object goes into the box lying along the box's long side, front end to the left, resting as it lay on the table (car on its wheels, shoe on its sole).
- First bring the box to the middle of the table, then pack the objects into it.
- Use one arm at a time; the other waits at its start pose.
- Pick each object with the arm on its side of the table; objects near the middle with either arm.
- Keep the box upright with its long side running left-right; move it only by its end wall as in S2.
- Open the gripper fully after every release.
- A smooth run takes about 800 steps; if steps run short, release the object in hand into the box and finish (S4) rather than starting another.

## Subgoals

### S1 (only when an object lies in the box's way) Clear the box's path
Done when: no object lies between the box and the middle of the table, and the gripper has let go.
How:
- Pick the object up as in S3 with the arm on its side and set it down further to that arm's side, already turned front end left where the wrist allows.

### S2 Bring the box to the middle
Done when: the box stands upright in the middle of the table between the arms, a little toward the robot, long side running left-right, and the gripper has let go.
How:
- When the box already stands there, skip this.
- Either arm can do it; each grips the box's end wall on its own side (right arm the right end wall, left arm the left end wall).
- Pinch the top edge of that end wall at its middle, one finger inside the box and one outside, the gripper leaning in over the box (right arm rpy about [20, 40, 10], left arm about [20, -25, -10]).
- Slide the box along the table toward the middle and toward the robot without lifting it, turning it so its long side runs left-right; then open and lift the hand away.
Watch for:
- Box tipped or turned → set it flat, grip its end wall again and straighten it.

### S3 Pack the four objects
Done when: all four objects lie in the box along its long side, front ends left, and the gripper has let go.
How (each object):
- Grasp it from above, gripper pointing down, fingers closing across the object's width: the toothbrush across its handle, the hammer across its handle nearer the head than the end, the car across its roof, the shoe across its laces.
- Before grasping, see which way its front end points; while carrying, turn the wrist so the front end ends up pointing left, fingers closing front-to-back (right arm rpy about [10, 0, 90], left arm about [10, 0, -90]).
- Seen from above, raising the yaw turns the held object counterclockwise: a front pointing away from the robot comes left with +90, one pointing toward the robot with -90, one pointing right needs half a turn.
- Carry it above the rim with its middle over the middle of the box's length, lower it until it nearly rests on the bottom or on the objects already in, open, and lift straight up.
- Lay the objects side by side across the box's width; when the bottom is full, lay the rest on top of those already in.
Watch for:
- Turn too large for the wrist → set the object down on the table part-way turned, grasp it again and finish the turn.
- Fingers close on nothing or the object slips → open and grasp it again.
- Object lying across the box, on the rim, near an end wall or front end right → grasp it again and lay it straight, centered, front end left.
- Object fallen onto the table → pick it up again as above.
- Box knocked out of line → straighten it as in S2 before the next object.

### S4 Finish
- Open both grippers fully, then return both arms to the start pose.

## Done checklist

All items are needed for the full score.

- C1 The car, the electric toothbrush, the hammer and the shoe all lie inside the box, each with its middle away from the box's end walls.
- C2 Each of the four objects lies along the box's long side with its front end (car nose, toothbrush head, hammer head, shoe toe) pointing left.
- C3 The box stands upright on the table with its long side running left-right.
- C4 Both grippers are open.
- C5 Both arms are back at the start pose.
