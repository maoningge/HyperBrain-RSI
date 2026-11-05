# play_stacking_toy

## Task card

Instruction: Place all stacking toy pieces onto the correct pegs.

Description: There is a stacking toy with four pegs and four types of pieces. The numbers of pieces in the four types are 4, 3, 2, and 1, and each peg matches one type. The robot needs to place all pieces onto their corresponding pegs correctly.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | No peg group is completed. |
| 10 | One peg group is completed with its pieces aligned on the correct peg and inserted into the base, with the gripper open. |
| 30 | Two peg groups are completed. |
| 60 | Three peg groups are completed. |
| 100 | All four peg groups are completed and the robot returns to origin. |

## Throughout

- The pieces come in four shapes, each with its own color: discs, squares, narrow rectangles and stars; how many pieces have each shape changes between layouts.
- The count of a shape, not the shape, picks its peg: the four alike go on the leftmost (tallest) peg, the three alike on the second from the left, the two alike on the third, the single piece on the rightmost (shortest) peg.
- At the start a piece can lie hidden under a gripper; if you count fewer than ten pieces, look again once that arm has moved away.
- Order of the groups: the smallest group first (the single piece, then the two alike, the three alike, the four alike), except the stars, which always come last whatever their count. A score level counts finished groups, so the small groups come first; a star that does not go down then cannot stand in the way of the other pegs.
- Before the first piece, locate all ten pieces (stars from two cameras, so that their length is measured), then call measure_pegs once (`from tools.play_stacking_toy.measure_pegs import measure_pegs`; `pegs = measure_pegs(robo)["result"]`). Use its peg points; do not work them out from the base yourself.
- Put every piece with stack_piece (`from tools.play_stacking_toy.stack_piece import stack_piece`): `stack_piece(robo, piece, pegs, k, n_below, shape, text=..., others=...)`, one piece per call. piece: its locate result; k: its peg; n_below: how many pieces that peg holds already; shape: "disc", "square", "rectangle" or "star"; text: the words that found it with locate (the tool locates it again after letting go to check it); others: the locate results of the pieces still on the table. The tool picks the hand, plans the whole move first, lowers a star by where its hole really is in the fingers, and reports result.seated.
- Count a piece on its peg only when stack_piece returns ok with seated True (or None: not checked; look at it in the next image). Never count a piece the tool did not report seated.
- Several stack_piece calls may go in one program; print each reply's ok, error and result.seated before the next.
- Never call home() or move an arm away between pieces: the tool moves the other hand aside when it is in the way. home() once, at the very end.
- A smooth run of all ten pieces takes about 850-950 steps at the tool's speeds; spend steps on moves, not on looking.

## Subgoals

### S1 Measure
Done when: all ten pieces are located with their shapes, and measure_pegs has returned the four peg points.
How:
- Locate the pieces from the start view; a star or any piece seen by the head camera only: locate it again with height= from a measured piece of the same shape, or from a wrist view.
- Write down the order of the groups and, for each piece, its peg and the words that found it.

### S2 Put every group except the stars
Done when: every piece that is not a star lies flat on its peg, threaded down over it, and both grippers have let go.
How:
- Groups in the order of the Throughout section, one stack_piece call per piece.
Watch for:
- "not_seated" → the piece was let go but lies off the peg or high: call stack_piece again with result.check (its new locate result) and the same n_below.
- "empty" (fingers closed on nothing) → locate that piece again and call stack_piece again.
- "blocked" → every try stopped on the peg's tip and the tool set the piece down flat at result.set_down: locate it there (hint from that spot) and put it again once the other pieces of its group are done. If result.holding is True, the hand still holds it above the peg: set it down flat on the table away from the base (straight down to the table, then open) first.
- "unreachable" → no hand can take it, not even through a relay spot: leave it for last and go on with the next piece.
- "no_budget" → open both grippers and go home now: the finished groups already count.

### S3 Put the stars
Done when: every star lies flat on its peg, threaded down over it, and both grippers have let go.
How:
- Same tool, shape "star", one star per call. result.centre says how the star's place in the fingers was found ("seen" in the wrist image, or "guessed").
- A star "not_seated" → call stack_piece again with result.check, while steps remain.

### S4 Finish
- Check in the head image that every peg holds its group and no piece is left on the table.
- Open both grippers fully, then return both arms to the start pose with home().

## Done checklist

All items are needed for the full score.

- C1 The single piece whose shape no other piece has is on the rightmost (shortest) peg.
- C2 The two pieces of the shape that has two are on the third peg from the left.
- C3 The three pieces of the shape that has three are on the second peg from the left.
- C4 The four pieces of the shape that has four are on the leftmost (tallest) peg.
- C5 Every piece lies flat, threaded down over its peg; none rests on a peg's tip or tilted against it.
- C6 Both grippers are open.
- C7 Both arms are back at the start pose.
