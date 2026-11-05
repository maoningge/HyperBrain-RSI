# push_T_random

## Task card

Instruction: Push the T-shaped block to align it precisely with the gray T-shaped pad.

Description: There is a thin gray T-shaped pad and a T-shaped block. The robot needs to push the T-shaped block until it is precisely aligned with and fitted onto the gray pad.

Demo data source: Teleop / Random eval-only

| Score | Condition |
|---|---|
| 0 | The target pose, reset, or no-lift condition is not satisfied. |
| 100 | The T-shaped block is within the target xy threshold, its orientation matches the target, the robot returns to origin, and the block is never lifted above the allowed height. |

## Throughout

- Move the T only with `slide(robo, m, start)` (`from tools.push_T_random.slide import slide`): it grips the T across its middle and slides it flat over the table onto the pad, moving and turning it in one go, then lets go and steps the hand aside, out of the head camera's view. The T stays on the table: never lift it (lifting it fails the episode at once and cannot be undone) and do not push it with a fist.
- One call is one grip. robo's planner picks the arm and how much of the move and the turn one grip can make: all of it when it can. When the T has to cross the middle of the table, the first call brings it as far as that arm reaches and the next call finishes with the other arm (slide moves the first arm out of the way itself).
- After every slide call measure with `m = t_offset(robo, block, pad, start=start, last=m)` (`from tools.push_T_random.t_offset import t_offset`): free, it gives the move and the whole turn (dyaw) the T still needs; pass the previous reply as last, and this m to the next slide.
- Steps run out before anything else (steps_left is in every reply): a slide call costs about 70-220 steps (more for a long move or a big turn), home() at the end about 40. Do not move an arm to a viewing pose, call look_at, or open and close the gripper yourself between calls.

## Subgoals

### S1 Find the T and the pad
Done when: the pad's and the T's locate results are kept.
How:
- Locate the pad once with `robo.locate("gray T-shaped pad", height=0.002)` and keep the result: the pad never moves. Without height it was usually not found, or the block was taken for it.
- The pad can be hidden under a gripper at the start; move that arm aside a little, then locate it.
- Locate the T by its colour ("red T-shaped block", "blue ...", "purple ...") while both an arm's wrist camera and the head camera see it, so its height is measured; keep this result as start for t_offset and slide.
- t_offset reads the stem directions from the outlines. Only when it returns stem_known False, tell from the head image whether the T's stem points the same way as the pad's (flipped=False) or the opposite way (flipped=True).

### S2 Slide the T onto the pad
Done when: t_offset reports the T within about 3 mm and 3 degrees of the pad.
How:
- `r = slide(robo, m, start)`, then `m = t_offset(...)`; repeat until within about 3 mm and 3 degrees. Usually one or two calls: the first brings the T onto the pad, a second short one corrects the last few mm and degrees; a crossing of the middle takes one more.
- Leave arm and speed as they are: the planner chooses the arm, and the slide runs at half speed so the T does not slip in the fingers.
Watch for:
- slide error missed: the fingers closed beside the T. Measure with t_offset and call slide again.
- slide error unreachable: no arm can grip the T where it is. Call home(), then measure and call slide again.
- t_offset's size_change_mm over about 10, or not_found: the fit is off, often an arm in the head camera's view. Move that arm a few cm further aside and measure again before the next slide.

### S3 Finish
- As soon as t_offset reports within about 3 mm and 3 degrees, or when about 60 steps are left: lift the last arm 5 cm straight up (home() does not check collisions), then call home().
- The episode ends by itself once the T is on the pad and both arms are home.

## Done checklist

All items are needed for the full score.

- C1 The T lies exactly on the gray pad, matching its position and angle.
- C2 The T was never lifted off the table.
- C3 Both arms are back at the start pose.
