# sweep_blocks_random

## Task card

Instruction: Pick up the broom, hand it over to the right hand, then use the dustpan to sweep the blocks.

Description: There is a broom and a dustpan on the left side, and the blocks are on the right side. The robot needs to pick up the broom, hand it over to the right hand, grasp the dustpan with the left hand, and sweep the blocks into the dustpan.

Demo data source: Teleop / Random eval-only

| Score | Condition |
|---|---|
| 0 | The blocks are not fully swept into the dustpan. |
| 100 | The dustpan is positioned left of the broom, stably placed upright on the table, all blocks are inside the dustpan, and the robot returns to origin. |

## Throughout

- The broom is a hand brush: a handle with a brush head at one end. The dustpan is a scoop with a long handle; objects go in over its front lip, the open edge opposite the handle.
- Every small object on the right half of the table is a block, whatever its shape; all of them go into the pan.
- The broom goes from the left hand to the right hand through the table: the left hand lays it down in the middle, the right hand picks it up there (a hand-over in the air often drops it). The left hand then holds the dustpan's handle and slides the dustpan along the table, never lifting it; the right hand does all the sweeping.
- Hand frame: rpy turns about the world x, then y, then z axis, so R(rpy) = Rz(yaw)·Ry(pitch)·Rx(roll). Once the right hand holds the broom, keep h = R(rpy)ᵀ·(head centre - TCP): the brush head's centre in the hand's own frame. For any later pose, the head's centre is TCP + R(rpy)·h; to put the head at a point p, send the TCP to p - R(rpy)·h.
- There is no partial score: keep about 90 steps to lay the broom down, let go and go home. The episode has 1000 steps and ends by itself as soon as the task is complete.

## Subgoals

### S1 Broom in the right hand
Done when: the right hand holds the broom near the end of its handle, brush head away from the robot, lifted clear of the table.
How:
- Measure the broom ("yellow broom", "broom", "hand brush") and its brush head ("brush head", "bristles") in two views (look_at with the left arm when needed): the handle's axis runs from the broom's centre toward the head.
- Left hand: open; grip the handle 2-4 cm short of the head, fingers across the handle, pointing down and tipped 20° forward (rpy [20, 0, axis - 90]); TCP z = max(0.776, broom top_z - 0.011). Come 7 cm above, go straight down (path="line", speed 0.6), close. Gap in status under 4 mm: missed: open, rise, try 2 cm farther from the head or 4 mm lower.
- Lift 7 cm. Lay it in the middle near the robot (its centre about x 0.01-0.09, y -0.12, at least 6 cm from every block), the handle running front to back and the head away from the robot (turn the yaw on the way); lower until the grip is 8 mm above where it gripped, open, rise 7 cm, return the left arm to its start pose.
- Measure the broom again (right wrist camera). Right hand: open; grip the handle 5 cm from its end nearest the robot, pointing straight down, fingers across the handle (rpy [0, 0, axis ± 90], the one nearer 0); TCP z = max(0.776, handle top_z - 0.011); close; check the gap. Compute h (Throughout) with the head's measured centre. Lift 7 cm and wait right of the table (x 0.40, y -0.25), clear of the objects.

### S2 Dustpan to the objects
Done when: the dustpan lies flat just left of the objects, its lip facing right, and the left hand holds its handle.
How:
- Find every small object on the right half of the table: count them in the head image and locate each (by colour and kind, e.g. "red block", "white ball").
- Measure the dustpan ("yellow dustpan", "dustpan") and its handle ("dustpan handle"). The lip's middle is the pan's centre plus half the pan's length in the direction away from the handle.
- Left hand: open; grip the handle near its end from above, fingers across it, tipped 20° forward (rpy [20, 0, handle axis ± 90]); TCP z halfway between the handle's top and its centre, within 0.785-0.805. Come 6.5 cm above, straight down, close. Gap under 5 mm: open, rise and try 8 mm lower or 2 cm farther along the handle.
- Slide it along the table at that height, never lifting, in straight moves (path="line", speed 0.45), turning the yaw at most 25° per move, until the lip faces right (+x) and its middle lies 5 cm left of the leftmost object, level with the objects' average y, and not left of x -0.06 (the right arm stops reaching there). Keep holding the handle; work out where the lip is from the left hand's pose (it turns and moves with the hand).

### S3 Sweep every object in
Done when: every object lies inside the pan, past the lip.
How:
- One object at a time, the one nearest the lip first. Before its stroke, slide the dustpan (left hand, straight moves) so the lip's middle is level with the object (same y) and at least 5 cm left of it.
- Tilt the broom so only the head's outer end rests on the table and the handle rises to the hand: roll the right wrist 20° from its grasp pose, the way that puts the head below the hand (R·h has a lower z). The head's centre then sits at z = 0.765 + (zc - 0.765)·cos 20° + (head length / 2)·sin 20°, zc being the head centre's height when the broom lay flat; aim the point a quarter of the head's length toward its outer end at the object's line (it is the part near the table).
- Set the head down 6 cm right of the object (come 6 cm above, straight down), push it straight to the left (path="line", speed 0.3) until the head is 3 cm past the lip into the pan, lift 6 cm and move back right of the objects so the head camera sees them.
- When the arm refuses the tilted pose, use a 10° tilt, then the broom flat (the grasp pose; head centre at zc).
- After each stroke look at the head image: the object should lie in the pan past the lip. Measure the others again before their strokes: a stroke can move them. An object that did not move: sweep it again 6 mm lower. On the lip or just outside: sweep it again from where it lies now.

### S4 Finish
Done when: the broom lies right of the dustpan, both hands are open, both arms are at the start pose.
How:
- Lay the broom on the table right of the dustpan: the head's centre about 13 cm right of the lip, level with it, 1 cm above zc; open the right hand and rise 6 cm.
- Open the left hand on the dustpan's handle without pushing it, rise 6 cm, then `robo.home()`.
- Look: the dustpan lies flat with every object inside, the broom right of it, clear of it.

## Done checklist

All items are needed for the full score.

- C1 Every object lies inside the dustpan's pan, none on its lip, its handle or the table.
- C2 The dustpan lies flat and upright on the table, not tilted and not resting on an object or the broom.
- C3 The broom lies on the table to the right of the dustpan, clear of it.
- C4 Both grippers are open, holding neither the broom nor the dustpan.
- C5 Both arms are back at the start pose.
