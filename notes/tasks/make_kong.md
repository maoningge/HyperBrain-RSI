# make_kong

## Task card

Instruction: Wait for the opponent to discard a tile, then declare a kong with the matching tiles.

Description: There is a Mahjong setup. The opponent first pushes out a tile. The robot needs to observe the discarded tile, identify the matching tiles on its side, and perform a valid kong action. The setup guarantees that a kong is possible.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | The kong declaration state is not completed. |
| 100 | The three matching Mahjong tiles are pushed down, the non-matching tiles remain upright on the table, the target tile is correctly grasped and placed at the required position, the gripper is open, and no invalid robot motion is detected. |

## Throughout

- A kong here is three jobs: push the three tiles that match the discard over so they lie face up, take the top tile of the flat stack nearer to you, and stand that tile upright at the right end of your row. The instruction says only "declare a kong"; the score needs all three.
- Push all three matching tiles over before touching the flat stacks; the score needs a moment when all three lie face up while the stack tile still lies face down.
- Every tile of your row that does not match must stay standing straight to the end; a slight lean already fails.
- The tiles of your row stand with narrow gaps; approach each tile from above and travel between places above the height of the row, never sideways at tile height.
- Never carry a gripper turned sideways through or low over the standing row: its wrist then rides at finger height and sweeps the tiles; turn a wrist only high above the tops, as hand_over and place_tile do.
- Work with the task tools in this order: look_row, row_layout, push_over, take_stack_tile, hand_over, place_tile (stand_tile runs the last two in one call); each returns what the next one needs (look_row also measures the flat stacks for take_stack_tile), and a look between them costs no steps.
- Steps: about 60 go to waiting, 130 to pushing, 100 from the last push to the drawn tile at the meeting point and 65 to handing it over and placing it; your look runs during the wait, which leaves room to retry one part. Each tool stops and reports once it has used twice its part: then look, change one thing and go on.
- Never call done() before the drawn tile stands in the slot with both grippers open; when something went wrong (a tile knocked over, the tile dropped, a tool refused), fix that and go on until the steps run out: success is checked at every step and ends the episode at once, so another attempt can only help.
- The episode ends by itself the moment the drawn tile stands in place with both grippers open; there is no return to the start pose in this task, so keep no steps for it.

## Subgoals

### S1 Wait for the opponent's discard
Done when: one opponent tile lies face up between the two rows and the opponent's arm is back up, away from the tiles.
How:
- The opponent's arm only moves while your actions run: start with look_row(robo, wait=65) as your first call; your arms rise while it discards and the images come after the discard.
- Wait a few steps more and look again only while the opponent's arm is still down.
- The discarded tile falls toward you and lies face up in front of the opponent's row.
Watch for:
- No face-up tile yet → wait more, then look again.

### S2 Find the three matching tiles
Done when: you know which three tiles of your row show the same face as the discard, and their centres from row_layout.
How:
- look_row (called in S1) raised both arms in front of your row with the wrist cameras tilted down at it; the two wrist images show every face of your row and the discard, and it also measured the flat stacks from that view and returned them as stacks.
- Then call row_layout with head-image pixels on the leftmost and the rightmost standing tile of your row and the number of standing tiles; take the matching tiles' centres from its xs by their place counted from the left end.
- Read the discard's face in a wrist camera; the head camera shows it too small.
- Your row faces you; read its faces in the wrist cameras, the head camera shows them only partly.
- The three matching tiles stand side by side in your row.
Watch for:
- Face unreadable or two groups look alike → move a wrist camera closer and compare suit and count before pushing; a wrongly pushed tile has to be stood upright again.
- row_layout returns bad_pitch or not_measured → an end pixel is off the end tile or the count is wrong: look at the locate overlays, fix the pixel or the count and call it again; it costs no steps.

### S3 Push the three matching tiles over, face up
Done when: the three tiles lie flat and face up on the far side of your row, and every other tile of your row still stands straight.
How:
- Call push_over with the three centres from row_layout's xs, its row_y and top_z, and row_xs=row_layout's xs; it pushes all three with one arm, the one on their side of the table when it reaches all of them.
- push_over closes the gripper into a fist pointing straight down with its two fingers closing across the row, one on your side of the tile and one on the far side (rpy [0, 0, 90]), so the hand is narrowest along the row; it comes down in front of each tile, pushes it over away from you just past the row line, pulls back toward you to in front of the row and only then lifts and moves above the tops to the next tile.
- When that pose is refused, push_over reads why: the arms would collide → the other arm goes back to its start pose and the same pose is tried again; this arm cannot reach the tile → it goes back to its start pose and the other arm pushes straight down. Only when neither arm reaches the tile straight down and no standing tile is close beside it does push_over push it with the fist tilted forward, the fingertips away from you, on the tile's top edge.
- Tip each tile away from you, one at a time, so it falls onto its back with the face up.
Watch for:
- push_over returns push_failed, or the scene shows a matching tile still standing → push_over again with that tile's x only.
- push_over returns stuck → that arm is low in front of the row: look, then move it straight back toward you and up before anything else.
- A tile fell toward you, face down → turn it face up; where it lies does not matter.
- A neighbouring tile leans or fell → stand it straight before going on.
- A pushed tile came to rest turned flat on the table but rotated → leave it.

### S4 Take the top tile of the nearer flat stack
Done when: the left gripper holds the top tile of the stack nearer to you, lifted clear, and nothing else moved.
How:
- Two stacks of two face-down tiles lie near the left end of your row, set back toward the opponent, one nearer to you than the other; only the top tile of the nearer stack counts.
- Use the left arm, jaws on the tile's two short ends, while it still lies face down.
- Call take_stack_tile with look_row's stacks: the left gripper is tilted forward with the fingertips away from you and its fingers closing along the tile's long axis on its short ends (rpy [42, 0, 0]); it comes in along the direction its fingers point, from in front and above, closes at the height of the top tile's middle and lifts a little.
- look_row's stacks is None → find the nearer stack in the head image and call take_stack_tile(robo, None, hint=[u, v]) with a pixel on it: it measures the stacks itself, turning the left wrist camera onto them.
Watch for:
- take_stack_tile returns bad_stack → the box is not the two stacks side by side: locate again with the hint on the nearer stack, from a left wrist view if needed.
- take_stack_tile returns empty → the jaws missed: locate the stacks again, from a wrist view if needed, before the next try.
- A matching tile still stands → put the stack tile back face down where it was and push that tile first.
- The lower tile came along or the stack slid → set the extra tile down away from the row and grasp the top tile again.

### S5 Hand the tile to the right arm in the air
Done when: the right gripper holds the drawn tile above your row, and the left gripper is open and away from it.
How:
- Call hand_over with row_layout's row_y and top_z right after take_stack_tile, and keep its hold for place_tile.
- hand_over does the hand-over: the left lifts the tile and, turning its wrist on the way, carries it above your row near the middle of the table, high above the tops, until its fingertips point horizontally to the right (rpy [90, 0, -90]) and the tile's face looks toward the lower right.
- The right comes in from the upper right, fingertips pointing to the left, away from you and down (rpy [-45, -45, 180]), and closes across the tile's face and back where the left holds it; only after it has closed does the left open and back away along its fingers and up.
- Never lay the drawn tile on the table to grip it again.
Watch for:
- hand_over returns no_pose → the left still holds the tile: call hand_over again with x a few cm farther right and height a little higher.
- hand_over returns right_empty or right_blocked → the left still holds the tile at the meeting point: call hand_over again once, then with height a little higher.
- The tile fell onto the table and lies flat with its long side along your row → take it again with take_stack_tile, passing {xy, top_z, thick} of where it lies, then hand_over again.

### S6 Stand the tile at the right end of your row
Done when: the tile stands upright at the right end of your row, in line with it, with the same gap as between the other tiles, and both grippers are open.
How:
- Call place_tile with row_layout's slot_xy and top_z, take_stack_tile's gap as tile_len and hand_over's hold: the right arm carries the tile to the right while turning its wrist until its fingertips point down and to the left, the wrist above and outside the row's right end and never over the row, the tile's face toward you (about rpy [49, 0, 90]); above the slot it goes straight down until the tile's bottom touches the table, then opens.
- Hold it upright, face toward you, and lower it until it stands on the table before opening.
- Put it as the next tile after the last one, in line with the row and with the same gap as the others.
- Open the right gripper; the left must already be open.
Watch for:
- The episode did not end after place_tile → check C1 to C4 in fresh images (a row tile leaning, the drawn tile off the slot, tilted or upside down, a gripper not open) and fix that one thing.
- place_tile returns turn_failed or lower_failed → it still holds the tile: read its log for the refused move, change one thing (a higher carry, the turn made in place first) and finish with the wrist outside the row's right end.
- Tile fell over after release → grasp it again and stand it in the same place.
- The last tile of the row was bumped and leans → stand it straight.

## Done checklist

All items are needed for the full score.

- C1 The three tiles that match the discarded tile lie flat on the table, face up.
- C2 Every other tile of your row stands upright.
- C3 The tile taken from the top of the nearer flat stack stands upright at the right end of your row, in line with the row and one gap after its last tile.
- C4 Both grippers are open.
