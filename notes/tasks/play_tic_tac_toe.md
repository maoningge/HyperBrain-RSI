# play_tic_tac_toe

## Task card

Instruction: Play tic-tac-toe as the first player and fill the board with the opponent.

Description: There is a 3-by-3 tic-tac-toe board. The robot plays as the first player, while the opponent follows a random strategy. The robot and the opponent take turns placing their marks until the board is filled.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | No player piece reaches a board cell, or the policy robot moves while the opponent robot arm is moving. |
| 10 | Any one player piece is placed on a board cell and the gripper is open. |
| 30 | Any two player pieces are placed on board cells. |
| 50 | Any three player pieces are placed on board cells. |
| 75 | Any four player pieces are placed on board cells. |
| 100 | All five player pieces are on board cells at the correct height and the gripper is open. |

## Throughout

- Your pieces are the five gold rings in a row between the robot and the board; the opponent arm across the table plays the four crosses.
- Winning is not scored: every cell just has to end up holding one piece, so any empty cell will do.
- Task tools: `from tools.play_tic_tac_toe.survey_board import survey_board`; `from tools.play_tic_tac_toe.place_ring import place_ring`; `from tools.play_tic_tac_toe.wait_opponent import wait_opponent`. Each turn is one place_ring call and one wait_opponent call; do not write your own pick-and-place or polling loop, and do not take cell positions from point_at on the head image (it puts a pixel on the table, below the raised board: far cells came out too far by more than a ring's tolerance).
- One ring per turn: after place_ring, call wait_opponent before the next ring. The opponent arm starts only once both your arms are back at the start pose and the ring counts as on its cell; keep both arms still there until it has set its cross down and returned to its own start (wait_opponent does exactly that), since moving while it moves fails the episode.
- A ring carried low knocks placed pieces out of their cells; the opponent then never moves and the game cannot be finished. place_ring carries every ring well above the pieces on the board: never lower the carry height to save steps.
- Steps: a game takes about 850 of them (about 65-90 per ring, the opponent's moves about 110 each). Keep the speeds the tools choose (empty hand at 2, holding a ring at 1: rings carried faster slipped out of the fingers); do not call home() between turns (place_ring brings the hand back itself).
- Run the game in one run_python loop and check each call's result there.

## Subgoals

### S1 Look once
Done when: survey_board has measured the board and the rings.
How:
- s = survey_board(robo)["result"] first thing, both arms at the start pose: it records the start pose and the first head image, moves the left hand to a look pose (its wrist camera sees the board and the rings) and measures them in two views. Keep s and pass it to every later call.
Watch for:
- board_not_measured → robo.obs(), find the board in the left wrist image, and call survey_board again only after moving nothing else; do not build cells from point_at.

### S2 Five turns
Done when: five rings lie flat in five cells, or the episode has ended.
How:
- r = place_ring(robo, s): it picks the empty cell, hand and ring the planner reaches cheapest (nearest row first), places the ring and brings the hand back to its start pose. It handles a slipping, missed or dropped ring itself (sets it back and takes it again, or finds it again from above and starts over). Pass cell= only to choose a cell yourself.
- Unless that was the fifth ring or result["episode_ended"], w = wait_opponent(robo, s): it returns once the opponent's piece is down and its arm is back, with the cell it took (added to s["taken"]).
- The episode ends by itself the moment the board is complete.
Watch for:
- missed or dropped returned (the tool could not find the ring again) → call place_ring again once; if it fails again, robo.obs() and find the ring, then place it yourself on the cell's centre (s["board"]["cells"][cell]). Never write ring dicts with guessed heights for place_ring: a ring read from one camera only is about a centimetre off on the raised board.
- no_move from wait_opponent → your ring is not counted as on its cell or a hand is away from its start: robo.obs(), locate the ring, set it flat on the cell's centre (s["board"]["cells"][cell]), bring both hands back to s["start"], then wait_opponent again.
- A cross pushed out of its cell by your hand → once the opponent arm is home, set it back flat in the middle of that cell.

### S3 Finish
- After the fifth ring the episode ends when all nine pieces lie in their cells; if it has not ended, robo.obs() and fix the piece that is off its cell, then open both grippers and return both arms to the start pose.

## Done checklist

All items are needed for the full score.

- C1 All five rings lie flat on the board, each centered in its own cell.
- C2 No ring rests on a cross or on another ring.
- C3 The four crosses lie flat in the other four cells, so each of the nine cells holds exactly one piece.
- C4 Both grippers are open.
