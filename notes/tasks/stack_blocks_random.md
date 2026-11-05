# stack_blocks_random

## Task card

Instruction: Stack the three blocks with different textures.

Description: There are three blocks with different textures on the table. The robot needs to pick them up and stack them into a stable pile.

Demo data source: DateGen / Random eval-only

| Score | Condition |
|---|---|
| 0 | No two-block stack is completed. |
| 15 | Any two of the three blocks are stacked, and the gripper is open. |
| 100 | All three blocks are stacked together and the robot returns to origin. |

## Throughout

- The three blocks are cubes of one size with different textures; the size changes between layouts.
- When other objects share the table, stack only those three cubes and leave everything else, block-shaped toys included, where it is.
- Any block can be the base, and the other two can go on in either order.
- Build the pile at the middle of the table, on the spot midway between the two grippers' start positions, where both arms reach it.
- Take each block with the arm on its side of the table; a block near the middle line can go to either arm.
- Only one arm holds a block at a time; the other waits at its start pose, away from the pile.
- Grasp every block from above, gripper pointing straight down, fingers closing on two opposite side faces with the block's center between them (rpy [0, 0, yaw], yaw lined up with the block's faces, whichever pair needs the smaller turn).
- When something sits right against one pair of faces, grip the other pair.
- Release every block with the fingers closing left-right (rpy [0, 0, 0]), so that each block sits square on the one below.
- Go down to a block and down onto the pile straight from above, and after opening leave straight up before moving sideways.
- When other objects lie between a block and the pile, carry the block above them.
- A smooth run takes about 260 steps.

## Subgoals

### S1 Put the base block at the middle
Done when: one block stands flat on the table at the pile spot, and the gripper has let go.
How:
- Open the gripper above the block, lower it straight down around the block, and close.
- Lift it a little, carry it over the pile spot while turning to rpy [0, 0, 0], lower it until it rests on the table, then open.
- Note the hand's position at this release: the next two blocks go down at the same place.
Watch for:
- Pile spot already taken by another object → build on the nearest clear spot near the middle of the table.
- Fingers close on nothing or the block slips → open, look again, and grasp it again.

### S2 Put the second block on the base
Done when: the second block rests flat on the base, centered on it, and the gripper has let go.
How:
- Grasp it as in S1 and lift it until its bottom is above the base's top.
- Carry it over the base with the hand at the base's release position (S1), lower straight down until it rests on the base or is just above it, then open.
- When the next block belongs to the other arm, that arm can set off while this one lifts clear and returns to its start pose; when it is on this arm's side, go from the pile straight to it.
- Check in the head image that the second block sits squarely on the base.
Watch for:
- From the wrist camera of a hand right above the pile, the lower blocks show past the top block's far side even when the pile is straight; judge centering in the head image, not by that rim.
- Block overhanging the base or tilted after release → grasp it again and set it down centered.
- Base pushed off the spot or pile knocked over → set the blocks apart on the table and start again from S1.

### S3 Put the third block on top
Done when: the third block rests flat on the second, centered on it, and the gripper has let go.
How:
- Same as S2, lifting the block until its bottom is above the second block's top and releasing at the same place.
Watch for:
- Same as S2.
- Third block cannot be placed → leave the two blocks stacked and open both grippers; that state already scores and the score is kept.

### S4 Finish
- Open both grippers fully, lift the last hand straight up off the pile, then return both arms to the start pose.

## Done checklist

All items are needed for the full score.

- C1 The three blocks form one pile on the table, each resting on the block below it.
- C2 Each block is centered on the block below it, none overhanging to one side.
- C3 Both grippers are open.
- C4 Both arms are back at the start pose.
