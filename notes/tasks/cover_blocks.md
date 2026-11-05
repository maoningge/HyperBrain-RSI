# cover_blocks

## Task card

Instruction: Cover the blocks from left to right, remember their colors, then uncover them in the order: red, green, and blue.

Description: There are three covers and three blocks arranged in a random order. The blocks are red, green, and blue. The robot needs to cover the blocks from left to right, remember the color under each cover, and then uncover the blocks in the order of red, green, and blue.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | No block-covering step is completed. |
| 5 | All three blocks are covered by cups from left to right. |
| 15 | After all blocks are covered, the red block is uncovered first while the green and blue blocks remain covered. |
| 30 | The red and green blocks are uncovered in order while the blue block remains covered. |
| 100 | All three blocks are first covered from left to right, then uncovered in red, green, and blue order; cup orientation remains valid and the robot returns to origin. |

## Throughout

- Left, middle and right are the robot's left to right, as the blocks stand at the start; the head image shows them in the same order.
- Each cup starts upside down in front of one block, on the robot's side of it; that cup covers that block and later uncovers it.
- Read the three block colors before anything moves and keep them in memory; once a block is covered its color cannot be seen.
- Every cup move is one call of move_cup (`from tools.cover_blocks.move_cup import move_cup`): it lifts the cup straight up slowly, carries it level with its rim over the blocks, sets it down upside down, and moves an empty gripper sideways only high above the cups. Do not move cups by hand unless it stops. Pass name= (the words that found the cups): it then measures each cup again from straight above before gripping it.
- The left arm moves the cups of the left and middle positions, the right arm the cup of the right position.
- Do not call home() before the end: move_cup moves the other arm out of the way when it is near.
- Keep every cup upside down, opening down, at all times.
- A smooth run takes about 650 steps.

## Subgoals

### S1 Read the colors and measure
Done when: the colors of the left, middle and right blocks are in memory, and you have the centres of the three blocks and of the three cups.
How:
- Read the colors in the head image before either arm moves.
- locate the three blocks and the three cups in the head image (free) and keep their centre_xyz.

### S2 Cover the left block
Done when: the left block cannot be seen, its cup stands upside down flat on the table over it, the middle and right blocks are still uncovered, and the gripper has let go.
How:
- move_cup(robo, "left", the left cup's [x, y], the left block's [x, y], name="<the words that found the cups>").
Watch for:
- move_cup ok False → its error says what happened: not_holding (locate that cup and call again); move_failed (status(): gap > 0 means the cup is still held; set it down upside down where it was before anything else).
- Cup resting tilted on the block, or part of the block showing beside the rim → move_cup it again from where it stands onto the block.
- A block covered out of turn → move_cup that cup back to its start spot, then cover the block whose turn it is.

### S3 Cover the middle block
Done when: the left and middle blocks are covered, the right block is still uncovered, and the gripper has let go.
How:
- move_cup(robo, "left", the middle cup's [x, y], the middle block's [x, y], name=...); its Watch for as in S2.

### S4 Cover the right block
Done when: all three blocks are covered by upside-down cups and the gripper has let go.
How:
- move_cup(robo, "right", the right cup's [x, y], the right block's [x, y], name=...); its Watch for as in S2.

### S5 Uncover the red block
Done when: the red block is in plain view, its cup stands upside down on the table in front of it, the green and blue blocks are still covered, and the gripper has let go.
How:
- From memory, take the position that hid red, and the arm for that position (Throughout).
- move_cup(robo, that arm, that block's [x, y], the [x, y] where that cup started, name=...).
- Check in the head image that the block now in view is red.
Watch for:
- The block in view is not red → move_cup the cup straight back over it, then uncover red.
- Cup tipped while carried or set down → stand it upside down again before the next cup.

### S6 Uncover the green block, then the blue block
Done when: no block is under a cup, all three cups stand upside down apart from the blocks, and the gripper has let go.
How:
- As in S5, its Watch for included, for the cup over green while blue stays covered; then the same for the cup over blue.

### S7 Finish
- home(): both arms back to the start pose (it opens the grippers).

## Done checklist

All items are needed for the full score.

- C1 The three blocks were covered in the order left, middle, right, each while the blocks to its right were still uncovered.
- C2 With all three blocks covered, the red block was uncovered first, while the green and blue blocks stayed covered.
- C3 Then the green block was uncovered while the blue block stayed covered, and only then the blue block.
- C4 No block is under a cup, and each block still stands where it started.
- C5 All three cups stand upside down on the table, opening down.
- C6 Both arms are back at the start pose.
