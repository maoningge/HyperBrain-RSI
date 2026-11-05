# swap_blocks

## Task card

Instruction: Swap the two blocks using the empty mat, pressing the button after each move.

Description: There are three mats, two blocks placed on two of the mats, and one button. The robot needs to swap the positions of the two blocks by using the empty mat as a temporary place. After each move, the robot must press the button.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | The swap sequence is not completed, or the button is not pressed after each move. |
| 100 | The two target blocks are swapped using the empty mat, the button is pressed once after each of the three moves, the blocks finish on each other's original mats, and the robot returns to origin. |

## Throughout

- Three round mats stand in a row, the button just in front of the middle mat on the robot's side; two mats hold a block each and one is empty.
- Left, middle and right are the robot's left to right; the head image shows them in the same order.
- The two blocks look identical: at the start, note which mats hold blocks and which is empty, and keep track of each block by the mat it lies on.
- Swap in three moves: (1) one block onto the empty mat; (2) the other block onto the first block's start mat; (3) the first block, from the mat that was empty, onto the second block's start mat.
- Choose the first block so that no move goes from the left mat to the right mat (no arm reaches over both): empty left mat → first the right mat's block (right → left, middle → right, left → middle); empty middle mat → first the left mat's block (left → middle, right → left, middle → right); empty right mat → first the middle mat's block (middle → right, left → middle, right → left).
- After each move press the button exactly once; never press it at any other time; an extra press cannot be taken back.
- The right arm does all three presses and is the arm you pass to move_block for all three moves. A block on the left mat can lie just out of its reach: move_block then finds this with the robot's planner, does that move with the left arm and sends the left arm back over its start position (its result arm says which arm moved it); otherwise the left arm stays at its start pose.
- Each move is one call of move_block (`from tools.swap_blocks.move_block import move_block`) and each press one call of press_times with n = 1 (`from tools.swap_blocks.press_times import press_times`). move_block lifts the block straight up, carries it over the other block and sets it down on the mat; it never drags it.
- Steps are tight: the whole run takes about 520–580 steps with these tools, and every extra move or a home() before the end makes it run out. Call home() only once, at the very end.

## Subgoals

### S1 Read the scene
Done when: you have locate results with a measured height for both blocks, the mats' centres and top, and the button's centre and top, and you know which mat is empty.
How:
- locate the blocks, the mats and the button in the head image (free).
- One move of the right arm, pointing down (rpy [0, 0, 0]), about 15 cm above the middle mat and a few cm toward the robot, so its wrist camera sees all three mats; obs() and locate them again there: use these results.
- Choose the block to move first by the rule above (no move from the left mat to the right mat); keep each block's latest locate result.
Watch for:
- The two blocks are one description ("red block"): pass hint (a head pixel on the wanted block) or take the candidate whose centre lies on the mat you mean.

### S2 Move 1: the first block onto the empty mat, then press
Done when: the first block rests centred on the empty mat, the gripper has let go, and press_times returned ok.
How (each move):
- move_block(robo, "right", that block's locate result, [x, y] of the target mat's centre, the mats' top_z).
- locate the moved block again (free) and check that its centre sits on the target mat; keep this result for its next move.
- press_times(robo, "right", the button's locate result, 1).
Watch for:
- move_block ok False → its error says what happened: not_holding (locate the block again and call again); move_failed (status(): gap > 0 means the block is still held; set it down on its mat or the target mat before anything else).
- Block off the target mat after the move → move_block it again onto the same mat before pressing.
- The other block knocked off its mat → put it back centred on that mat before pressing.
- press_times ok False → follow its error; after ok True do not press again.

### S3 Move 2: the other block onto the first block's start mat, then press
Done when: the second block rests centred on the first block's start mat, the gripper has let go, and the button has been pressed once more.
How:
- As in S2, its Watch for included.

### S4 Move 3: the first block onto the second block's start mat, then press
Done when: each block rests centred on the mat where the other started, the mat that was empty at the start is empty again, and the button has been pressed a third time.
How:
- As in S2, its Watch for included, with the first block's locate result from its check after move 1.

### S5 Finish
- home(): both arms back to the start pose (it opens the grippers).

## Done checklist

All items are needed for the full score.

- C1 Move 1 lifted one block onto the mat that was empty, and the button was then pressed once.
- C2 Move 2 lifted the other block onto the first block's start mat, and the button was then pressed once.
- C3 Move 3 lifted the first block onto the second block's start mat, and the button was then pressed once.
- C4 The button was pressed exactly three times in all and is fully back up.
- C5 Each block rests centered on the mat where the other block started, and the mat that was empty at the start is empty.
- C6 Both arms are back at the start pose.
