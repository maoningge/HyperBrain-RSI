# build_tower

## Task card

Instruction: Build a stable multi-layer tower with the wooden blocks and boards.

Description: There are wooden blocks and wooden boards on the table. The robot needs to place each board or block on the supports below it, keep each layer centered over the layer beneath it, and keep all pieces upright.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | No tower layer is completed. |
| 10 | The lower board is placed across two upright supports, remains stable and centered on them, and the gripper is open. |
| 30 | The middle board is placed on the completed lower layer, stays centered over it, and all lower and middle pieces remain upright. |
| 100 | The full tower is completed with the top pieces, all eight pieces remain upright, each layer stays centered over the layer below it, the gripper is open, and the robot returns to origin. |

## Throughout

- Pieces: two flat boards (the longer one is the lower board, the shorter one the middle board), four identical small supports, a small plank and a triangular roof.
- Build each layer on one support that started on the left half of the table and one that started on the right half; the supports look identical, so record each support's start side and keep track of it.
- Carry a support on the left with the left arm and one on the right with the right arm.
- Pick up the plank and the roof with the arm on their side of the table.
- Build in this order: two supports on the table, lower board, two supports on the lower board, middle board, plank, roof.
- Each support, the plank and the roof take one grasp; each board takes one grasp per arm at the same time.
- Grasp every piece from above with the gripper pointing down, and turn it only about the vertical.
- Keep on top the face that was on top at the start; a support, board or plank turned onto another face looks unchanged but no longer counts as upright.
- Lower each piece until it rests on its target, then open the gripper; do not drop it.
- Before each release, measure the piece's offset from its target in the holding arm's wrist image and correct it; the allowed offset shrinks toward the top of the tower. place_plank() and place_roof() do this for the two top pieces.
- Steps are short: spend steps on moves, not on looking.
- When both grippers close or open together (the two supports of a layer, the two ends of a board), use `robo.gripper("both", value)`: one command, half the steps of two ("both" works for gripper only).
- Keep moves at the default full speed, also when carrying: a carry at half speed takes about twice the steps.
- Every piece is the same grasp at yaw and yaw + 180. Before a move of your own that turns the wrist (to grasp a piece, or to carry it with move or move_both), take its rpy from best_rpy(); transfer() and transfer_both() choose by themselves. A wrist turned the long way round cost 50-190 steps, and a wrist near the end of its range refused every straight move.
- Check placements in the head image and the two wrist images that obs() returns for free; call look_at only when those images leave a placement unclear.
- Build the tower just beyond where the lower board lies (S1, S2); over its centre, pointing straight down, moves near the height of the top pieces can fail as unreachable or no_line, and a small tilt of the fingertips (roll or pitch) reaches higher; transfer() tries those tilts by itself.
- Cross or approach the tower only with transfer() (one arm) or transfer_both() (a board in both grippers, or both empty arms): straight up, level across, straight down, at a clear_z chosen as its docstring says. The two supports standing on the table are already the tower. Moves that sank while crossing the tower, or crossed it with the carried piece or the open fingertips below the tower's top, knocked placed pieces over, and none of those episodes got further.
- Place the plank and the roof only with place_plank() and place_roof(), never with moves of your own: each grips its piece from the table, carries it high over the tower, lowers it slowly until it rests on its target, opens fully, leaves straight up (sliding out along the boards first when straight up is out of reach) and moves the arm aside. Carries of these pieces written by hand passed through the tower and knocked the middle board off, and a roof turned by hand ended on its side.
- Release a piece by opening the gripper fully (1); at 0.6 the fingers still held the plank and the next move dragged it off the tower.
- Task tools: `from tools.build_tower.transfer import transfer`; `from tools.build_tower.transfer_both import transfer_both`; `from tools.build_tower.best_rpy import best_rpy`; `from tools.build_tower.place_plank import place_plank`; `from tools.build_tower.place_roof import place_roof`.

## Subgoals

### S1 Stand two supports on the table beyond the lower board
Done when: one support from the left half and one from the right half stand upright on the table at the tower's place (Throughout), just beyond the lower board's far edge and as far apart as the board's ends, and both grippers have let go.
How:
- The order of the two supports is not scored: carry both at once with move_both when their paths stay apart, otherwise left arm first, then right arm.
- Grip a support from above with the fingers on its two long sides.
- Turn it while carrying so that its long side points away from the robot, across the board it will hold.
- Set each one just beyond the lower board's far edge, behind the board's end on that arm's side.
- Before moving the board, check in the head image and a wrist image that each board end will land on one support, centered under the board's width.
Watch for:
- Support tipped, on another face, or pushed by the arm → set it upright again before moving the board.

### S2 Move the lower board onto the two supports
Done when: the lower board lies level across both supports, both supports still stand upright, and both grippers have let go.
How:
- Go from the two supports to the board's ends with transfer_both() (both empty arms): straight up, level, straight down, with clear_z above the supports' tops by the open fingertips. A single move that turned both wrists and sank on its way from the supports to the board swept an open finger into both supports and knocked them over, and the episode never recovered.
- Grip each end of the board inward of its support: the open fingers reach past the board's far edge, right where the supports stand, so a finger coming down level with a support lands on it.
- Close both grippers on the lower board at the same time, each near its own end, fingers on the board's near and far edges.
- Lift it, carry it straight away from the robot over the supports without turning it, lower it until it rests, then open both grippers.
- Before opening, check in the head image and both wrist images that each end rests on its support and the board is level.
Watch for:
- Board tilted, one end on the table, or a support knocked over → lift the board with both arms, stand the support up again, and set the board again.

### S3 Stand the other two supports on the lower board
Done when: the two remaining supports, one from each start side, stand upright on the lower board, centered across its width, one toward each end under where the middle board's ends will rest, and both grippers have let go.
How:
- Left arm takes the remaining left support, right arm the remaining right one, both at once with move_both when their paths stay apart, as in S1.
- Set each inward of the lower board's end, under where the middle board's end will rest.
- Long side across the board, centered between the board's near and far edges.
- Before opening, check in the holding arm's wrist image that the support stands fully on the board, not over its near or far edge.
Watch for:
- Support near the board's edge or askew after release → grip it again and re-center it.

### S4 Move the middle board onto the upper supports
Done when: the middle board lies level across both upper supports, centered over the lower board, all four supports still stand upright, and both grippers have let go.
How:
- Record the TCPs at which both grippers let go of it: place_plank() needs the board's centre and top from them.
- Same two-arm grip and carry as the lower board, without turning it.
- Grip it near its two ends, the two grippers as far apart as the board allows; grips closer together collided at the forearms and the move did not start.
- Go from the tower to the board and carry it back with transfer_both(), with clear_z above the upper supports' tops by the open fingertips on the way there and by the board's hang on the way back.
- Measure the middle board's center against the lower board's center in the head image and both wrist images before opening the grippers.
Watch for:
- Middle board off center, tilted, or a support knocked over → lift the board with both arms, fix the support, and set the board again.

### S5 Lay the plank on the middle board
Done when: the plank lies flat at the middle board's center, its long side along the boards, and the gripper has let go.
How:
- Locate the plank (its locate result, measured in two views, lets the tool also correct where along the plank the fingers closed), then call `place_plank(robo, arm, plank, center, top_z)` with the arm on the plank's side; it grips, turns, carries, places, opens and moves the arm aside by itself.
- center: the middle board's centre from your records, the midpoint of the two TCPs at which you let go of it. top_z: the middle board's top, (TCP z when you let go of it) + (its top_z - TCP z when you gripped it on the table). When unsure, give the higher value: the tool carries above it and then lowers slowly until the plank touches.
- Keep its result: result["center"] and result["top_z"] are the plank's centre and top for place_roof().
Watch for:
- ok False: read error and result["stage"]; with result["holding"] True the plank is still in the gripper. Fix the cause (a wrong top_z, the other arm in the way) and call again; do not finish the placement with moves of your own.
- Plank off center or skewed after release → grip it again and place it again with place_plank().

### S6 Set the roof on the plank
Done when: the roof stands apex up at the plank's center, its ridge across the plank, and the gripper has let go.
How:
- Call `place_roof(robo, arm, roof, center, top_z)` with the arm on the roof's side, roof = its locate result or its centre [x, y], and center, top_z from place_plank()'s result. From above the roof it finds the roof's two bottom edges in the wrist image and grips midway between them, fingers on the two triangular faces.
- The roof starts apex up with its ridge pointing away from the robot, which is how place_roof() grips it: do not roll or turn it yourself. Seen at a slant from the head camera, an upright roof can look like a wedge lying on its side; rolling it "upright" laid it on its side and the episode ran out of steps.
Watch for:
- ok False: as for place_plank(); call again after fixing the cause.
- Roof lying on a sloped face in the wrist images → stand it apex up again before placing.

### S7 Finish
- Open both grippers fully, then return both arms to the start pose without touching the tower.
- A complete tower without the return to the start pose earns only a partial score.

## Done checklist

All items are needed for the full score.

- C1 The lower board lies level across two upright supports standing on the table.
- C2 Of those two supports, one started on the left half of the table and the other on the right half.
- C3 The other two supports stand upright on the lower board.
- C4 The middle board lies level across those two supports, centered over the lower board.
- C5 The plank lies flat at the center of the middle board, its long side along the boards.
- C6 The roof stands apex up at the center of the plank, its ridge across the plank.
- C7 Every support, both boards and the plank have the same face on top as at the start.
- C8 Both grippers are open.
- C9 Both arms are back at the start pose.
