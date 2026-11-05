# pour_balls_into_vase

## Task card

Instruction: Pour all the balls from the cup into the vase.

Description: There is a cup containing many small balls and a vase. The robot needs to pick up the cup and pour all the balls into the vase.

Demo data source: Teleop

| Score | Condition |
|---|---|
| 0 | Not all balls are transferred into the vase. |
| 100 | All seven balls are inside the vase, the cup is upright, and the robot returns to origin. |

## Throughout

- One tool does the task: measure the cup and the vase, then call pour_balls(robo, cup, vase). It plans the route with robo's planner (which arm grips, whether the other arm must pour), grips the cup, sets it down on the table for the other arm when that arm must pour, pours from beside the vase and ends with both arms at the start, the pouring arm still holding the upright cup.
- Keep the empty cup upright in the hand at the end; do not set it down. The score needs the balls in the vase, the cup upright and both arms back at the start; it does not look at the grippers (an exception to R1).
- Never open a gripper while the cup is tipped: a released tipped cup fell over.
- Grip the cup by its wall from the front, never by its rim from above: fingers over the rim pinch the balls and the cup does not empty.
- Move the cup sideways only with its bottom above the vase's rim: a cup carried lower hit the rim and fell.
- Pour from beside the vase, the cup's centre a little to the pouring arm's side of the vase's centre, tipping towards the vase: a cup tipped right above the opening threw the balls past it.
- Task tools: `from tools.pour_balls_into_vase.pour_balls import pour_balls`.

## Subgoals

### S1 Measure the cup and the vase
Done when: robo.locate gave the cup's and the vase's center_xyz, each measured in two views.
How:
- cup = robo.locate("yellow cup"); vase = robo.locate("vase") (or the vase's colour and "vase").
Watch for:
- needs_second_view → robo.look_at() without arguments, then locate again.

### S2 Pour
Done when: the episode ends.
How:
- r = pour_balls(robo, cup, vase).
- Error missed_cup → locate the cup again and call pour_balls again.
- Error refused → result["phase"] says where it stopped: look at the images, then finish that part by hand in the same way (cup bottom above the rim when moving sideways, pour from beside the vase, upright before any release).
- ok True and the episode has not ended → look at the images: balls still in the cup → carry it at the same height to beside the vase again and tip it towards the vase; an arm not at its start → move it there, the cup kept upright.

## Done checklist

All items are needed for the full score.

- C1 All seven balls are inside the vase.
- C2 The cup is upright (held in the hand is fine).
- C3 Both arms are back at the start pose.
