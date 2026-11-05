# arrange_largest_number_random

## Task card

Instruction: Arrange the numbers from left to right to form the largest possible number, and place them on the pad.

Description: There are several number tiles on the table and a pad for placement. The robot needs to determine the order that forms the largest possible number, then place the four numbers on the pad from left to right in that order.

Demo data source: DateGen / Random eval-only

| Score | Condition |
|---|---|
| 0 | No digit is placed correctly. |
| 5 | Any one digit is placed on its correct pad in descending-number order, with valid orientation and the gripper open. |
| 15 | Any two digits are correctly placed. |
| 25 | In a 5-digit layout, any three digits are correctly placed. |
| 30 | In a 4-digit layout, any three digits are correctly placed. |
| 40 | In a 5-digit layout, any four digits are correctly placed. |
| 100 | All digits are correctly ordered on the pads, have valid orientation, and the robot returns to origin. |

## Throughout

- The digits are puffy number pieces lying face up, four or five of them, all different; their color changes between layouts. The pads are round wooden discs in one row across the table, one pad per digit.
- In the head image the robot's left is the image's left.
- Read each digit as seen from the robot, the top of the glyph toward the far side of the table; a 6 and a 9 differ only in which end is up.
- The largest digit goes on the leftmost pad, the next largest on the pad to its right, and so on down to the smallest on the rightmost pad.
- Keep every digit flat and face up and turn it only about the vertical; set each one down straight, top of the glyph toward the far side.
- With the gripper pointing straight down, the wrist image turns with the wrist; at rpy [0, 0, 0] its top is the far side of the table.
- When other objects lie on the table, they are not part of the task: leave them in place, carry digits above them, and relay on free table.
- An object lying where a hand-over would set the digit down (between the arms, about 10 cm nearer the robot than the pad row) → pass place_digit spot=[x, y]: a point of free table between the arms in front of the pad row, clear of the digits.
- The tools do every move: park(robo) once at the start; look_digit(robo, digit) to read a digit you are not sure of; place_digit(robo, digit, pad, ...) once per digit, in any order. place_digit puts the digit straight on its own pad: it chooses the hand, hands the digit from one hand to the other when one hand cannot do it all, moves a hand that is in the way, and leaves the hand open above the pad. Add no moves of your own: steps are limited, and thinking, looking and measuring cost none.
- The tools are plain functions taking robo first: place_digit(robo, ...), not robo.place_digit(...).
- No arm goes home between digits: one robo.home() after the last digit brings both arms home together.
- Steps: park about 25-40, a digit placed by one hand about 50-80, one handed over about 105-155, home() about 40-50. All the digits use about half of the episode or less; the rest is for a look and a second try.

## Subgoals

### S1 Read the digits
Done when: you know every digit's value and place and the pad it goes to, and have a locate result for every digit and every pad.
How:
- First program: park(robo) (at the start pose the fingers hide digits near the robot's sides; parked, each wrist camera sees its half of the table), then robo.obs().
- Read the head image and both wrist images. Count the pads; there is one digit for each.
- Sort the digits from largest to smallest and pair them with the pads from left to right.
- locate every digit and every pad with a general phrase and the head pixel of the one you want, e.g. locate("purple number", hint=[u, v]) and locate("wooden pad", hint=[u, v]). Never put the digit's value in the phrase ("number 7"): locate matches shapes and colours, not digits, and such phrases have found nothing or the same piece for two digits.
- Before the first place_digit, look_digit(robo, digit) at every digit you read as 1 or 7: turned a little, a 7 looks like a 1 from the head camera, and this misreading costs this task more than anything else. Look the same way at a 6 or 9 you are not sure of, at a digit whose outline locate measured about square (length_m close to width_m), and at one turned near an eighth of a turn.
- In look_digit's wrist image the digit stands upright when wrist_turn is its turn; if it leans, its turn is wrist_turn plus the lean (positive when its top leans left). Pass that turn to place_digit, and look_digit's digit as the digit.
- The digits are all different: two that read the same means one is misread; look_digit at both before going on.
- Finish all of this before the first place_digit.
Watch for:
- Fewer digits seen than pads → a digit lies hidden; look in both wrist images, or look_digit where it should be.
- A glyph that could be a 6 or a 9 → decide by which end points to the far side of the table.

### S2 Put each digit on its pad
Done when: every pad holds its own digit, and both grippers are open.
How:
- One call per digit: place_digit(robo, digit, pad, turn=..., others=[...]) with the locate results of S1, turn where you looked, and others the locate results of the digits not placed yet (a hand-over keeps clear of them). Several calls may go in one program; stop at the first that returns ok False.
Watch for:
- unsure_turn → look_digit(robo, digit) (the hand is already over it), read the turn in its image and call again with turn=.
- missed → locate the digit again where it lies and call again.
- unseen → look at the head image: the digit on its pad, centred and upright → go on; otherwise locate it where it lies and call place_digit again with the same pad, if over 150 steps are left.
- no_route after a hand-over (the digit lies at relay) → locate it there and call again with that result.
- short_steps → robo.home() at once (S3).
- Still off after the call (offset_m over 1.2 cm or turn_after over 15 degrees, or the head image shows it off its pad's centre or turned) → locate it where it lies and call place_digit again with the same pad, if over 150 steps are left.
- A digit on the wrong pad → move it to free table first, then fill each pad with its own digit.

### S3 Finish
- robo.home(): both arms home together, both grippers open. The episode ends by itself when every digit is right.
- If the episode is still running after home(), look at the pads in a fresh head image. A digit clearly off its pad, turned or on the wrong pad, with over 200 steps left → fix it with place_digit and robo.home() again, then look again; up to three fixes. Otherwise call robo.done() to end the episode; when it answers with error code confirm, call robo.done() once more.

## Done checklist

All items are needed for the full score.

- C1 Every pad holds exactly one digit, centered on the pad.
- C2 Read from the robot's left to right, the digits on the pads form the largest number they can make, the largest digit on the leftmost pad.
- C3 Every digit lies flat and face up on its pad, set straight with the top of its glyph toward the far side of the table.
- C4 Both grippers are open.
- C5 Both arms are back at the start pose.
