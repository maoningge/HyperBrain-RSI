# stack_bowls_random

## Task card

Instruction: Stack the three bowls together.

Description: There are three bowls. The robot needs to stack all the bowls together.

Demo data source: Teleop / Random eval-only

| Score | Condition |
|---|---|
| 0 | No two bowls are stacked correctly. |
| 15 | Any two bowls are stacked upright and the gripper is open. |
| 100 | All three bowls are stacked together, all bowls are upright, the bottom bowl is strictly and stably placed on the table, and the robot returns to origin. |

## Throughout

- Move one arm at a time; never hold two bowls at once.
- The three bowls look identical; their color changes between layouts. Tell them apart by position.
- Grasp a bowl by its rim, one finger inside and one outside.
- Use the arm on the bowl's side of the table.
- Grasp a bowl you will carry at the rim point on the carrying arm's side (left arm: the bowl's leftmost point; right arm: its rightmost), fingers closing across the wall; its release point then lies on that arm's side of the base.
- A bowl held by its rim hangs tilted, its far side lowest, and the wider the bowl the lower it hangs.
- Its lowest point reaches 9-14 cm below the TCP. Carried lower than that over another bowl, it knocked the stack sideways; place_on works out the carry height from the bowl's measured size.
- Do not carry a held bowl by hand, and do not tilt the wrist by hand to level it: by-hand carries went low and knocked the stack, and a bowl slipped out of a tilted grip. When place_on returns no_lift or no_carry, set the bowl back down where it stood (a relative move straight down, then open), then use the other arm or a base nearer the robot.
- Move an empty arm at full speed. Carry a held bowl at speed 0.6 (place_on does) and lower it into the base at 0.3.

## Subgoals

### S1 (optional) Move the base bowl toward the middle of the table
Done when: the base bowl stands upright on the table near its middle, and the gripper has let go.
How:
- Any bowl can be the base.
- Set the base bowl down near the middle of the table before stacking onto it, with `place_on(robo, arm, text, bowl, [x, y])`: [x, y] is the table point where its centre should stand. By hand this move took 160-340 steps; place_on takes about 100.
- Take as base the bowl nearest the middle between the arms, and of two such the one nearer the robot: the arms lift higher over the half of the table nearer the robot. When a carrying arm's release point (S2) would lie past the middle on the other arm's side, move the base first: carries to such points had to go lower and failed.

### S2 Put a second bowl into the base bowl
Done when: the second bowl sits nested inside the base bowl, upright, and the gripper has let go.
How:
- Lower the bowl until it rests in the base bowl, then open the gripper; do not drop it from above.
- The carried bowl may hang tilted; it settles upright once it rests in the base bowl.
- Releases on the carrying arm's own side of the base nested.
- Right after closing on the rim (before lifting, or after a short check lift), call `place_on(robo, arm, text, bowl, base)` (`from tools.stack_bowls_random.place_on import place_on`) with the locate words, the held bowl's locate result from before the grasp and the base's locate result: it lifts, measures how low the bowl hangs, levels a tilted bowl by slow wrist turns, carries it with its lowest point above the base, lowers it straight in, opens and backs off; then look.
- Print place_on's result: hang_m, tilt_deg, tilt_after, turned_deg and levels say how the bowl hung and whether the turns levelled it.
Watch for:
- place_on returns no_lift or no_carry → set the bowl back down where it stood, then move the base nearer the middle and the robot (S1) or carry with the other arm, grasping the bowl on that arm's side.
- place_on fails with levels showing the tilt not falling as the wrist turned → lower the bowl back onto the table where it stood, open, grasp the rim again with more of the wall between the fingers, and call place_on again.
- place_on returns dropped → locate the bowls again and grasp the fallen bowl by its rim when it stands upright.
- Gripper closes on the rim but the bowl does not lift → open and grasp the rim again.
- Bowl still leaning on the rim right after release → look again a moment later before grasping it again.
- Bowl not nested after release → grasp it by the rim again and re-place it.

### S3 Put the third bowl on top
Done when: all three bowls are nested in one stack, all upright, and the gripper has let go.
How:
- Same as S2, releasing into the top bowl of the stack.
- For place_on, locate the stack's top bowl as "<color> bowl" with a hint on the stack and pass that result as base; "<color> bowl stack" is not found.
Watch for:
- Third bowl cannot be placed → leave two bowls stacked upright and open both grippers; that state already scores and the score is kept.

### S4 Finish
- Open both grippers fully, then return both arms to the start pose.

## Done checklist

All items are needed for the full score.

- C1 The three bowls form one stack, each nested in the one below it.
- C2 Every bowl is upright.
- C3 The bottom bowl lies flat on the table.
- C4 Both grippers are open.
- C5 Both arms are back at the start pose.
