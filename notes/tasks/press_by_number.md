# press_by_number

## Task card

Instruction: Press the two red buttons the required number of times according to the number cards, then press the blue button to confirm.

Description: There are two number cards, two red buttons, and one blue confirmation button. The robot needs to read the numbers, press each red button the corresponding number of times, and then press the blue button to confirm. Pressing the blue button ends the task immediately.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | The required press counts or confirm sequence is not completed exactly. |
| 100 | Button `0` is pressed exactly the number shown by `num0`, the blue confirm button is pressed, button `1` is pressed exactly the number shown by `num1`, the blue confirm button is pressed again, and the robot returns to origin. |

## Throughout

- The blue button is pressed twice: once after the first red button and once after the second. The card's description says one blue press ends the task, but its scoring row and the scoring code need both.
- Every push that takes a cap down from fully up counts as a press, the first one and any test push included; a push made while the cap is still down does not.
- Never press a button more times than required: one extra press fails the episode at once and cannot be undone.
- Press with the gripper closed into a fist, fingertips down, on the center of the button.
- Press buttons only with press_times (`from tools.press_by_number.press_times import press_times`), one call per button with that button's number of presses: it stops above the cap's centre in a move of its own, then pushes and lifts that many times, counting in its own loop.
- Never move a fist onto, into or down onto a button with a move of your own, not to approach, test or check: a touch that takes the cap down is a press you did not count.
- Count presses only from press_times' presses_done, never from images: the fist hides the cap and a look cannot tell a counted push from a missed one. After press_times returns ok, never push that button again, not even to check.
- Only one arm is at a button at a time; the other waits out of the way, at its start pose or lifted clear of the buttons on its own side.
- The start pose is checked only after the last blue press, with the blue button back up; returns between buttons are not checked.
- Between buttons, lift the arm that just pressed clear of the buttons and leave it there instead of returning to the start pose; return both arms once, at the end.

## Subgoals

### S1 Read the cards
Done when: the numbers on both cards are known, which card goes with which red button, and all three buttons are measured with locate.
How:
- Each card stands behind one red button; the left card goes with the left red button, the right card with the right one.
- Keep both numbers in memory; they cannot be seen while an arm covers the buttons.
- Measure each button with locate before the first press and keep the results for press_times; on needs_second_view, bring a wrist camera over the buttons pointing down, well above them, and locate again.

### S2 Press the left red button as many times as the left card shows
Done when: press_times returned ok with presses_done equal to the left card's number, and the left arm is lifted clear above the buttons.
How:
- Use the left arm.
- Call press_times(robo, "left", left_red, n_left) once, with left_red the button's locate result and n_left the left card's number.
Watch for:
- press_times returned ok False → read presses_done, fix what its error names, then call it again for the missing presses only (the card's number minus presses_done).

### S3 Press the blue button once
Done when: press_times returned ok with presses_done one, and the right arm is lifted clear above the buttons.
How:
- Use the right arm.
- One press only: press_times(robo, "right", blue, 1).

### S4 Press the right red button as many times as the right card shows
Done when: press_times returned ok with presses_done equal to the right card's number, and the left arm is lifted clear above the buttons.
How:
- First move the right arm out to its own side, pointing down, from the blue button's locate result: robo.move("right", xyz=[blue_x + 0.10, blue_y - 0.05, blue_top + 0.12], rpy=[0, 0, 0], path="line") (10 cm further right, 5 cm nearer the robot, 12 cm above its top).
- Use the left arm: press_times(robo, "left", right_red, n_right) once, with n_right the right card's number.
Watch for:
- press_times refused for a collision with the right arm → move the right arm further toward its own side, then call press_times again for the missing presses only.

### S5 Press the blue button once more and finish
- First move the left arm out to its own side, pointing down, from the left red button's locate result: robo.move("left", xyz=[left_x - 0.10, left_y - 0.05, left_top + 0.12], rpy=[0, 0, 0], path="line") (10 cm further left, 5 cm nearer the robot, 12 cm above its top).
- Press it once with the right arm, then open both grippers and bring both arms to the start pose.
- Call press_times for one press of the blue button and then robo.home() in the same program; the episode ends once both arms are back with the blue button up.

## Done checklist

All items are needed for the full score.

- C1 The left red button was pressed exactly as many times as the left card shows.
- C2 After that, the blue button was pressed once.
- C3 After that, the right red button was pressed exactly as many times as the right card shows.
- C4 After that, the blue button was pressed once more.
- C5 Both arms are back at the start pose.
