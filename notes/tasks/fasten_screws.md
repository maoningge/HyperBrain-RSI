# fasten_screws

## Task card

Instruction: Insert and tighten each screw into the nut of the same color.

Description: There are three screws and three nuts on the table. The screws and nuts come from five possible colors: red, blue, gray, yellow, and purple. In each episode, three different colors are selected, and the robot needs to match each screw with the nut of the same color, insert it, and tighten it. The screw positions vary within a small range, while the nut positions vary within a larger range. If a handover is needed, the robot can first place the screw in the middle and then let the other arm pick it up and fasten it.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | No nut is fastened onto its matching bolt. |
| 20 | Any one nut is upright, aligned with its matching bolt, rotated onto the bolt to the required depth, and the gripper is open. |
| 50 | Any two matching nut-bolt pairs are fastened correctly. |
| 100 | All three nut-bolt pairs are fastened, the gripper is open, and the robot returns to origin. |

## Throughout

- The card's "screws" are the bolts: each a hex base with a threaded shank pointing up, fixed to the table. The nuts are the loose flat hex rings standing on the table. Screw each nut down onto the bolt of its own color.
- In the images the purple parts look light pink and the gray parts look white; pair every nut with its bolt by color before moving anything.
- Two tools do the work: park(robo) first, then locate every nut and bolt, then fasten_all(robo, pairs). Call them as the subgoals say; write your own code only where a subgoal says so.
- A nut counts only when it has gone down the thread by turning: never press a nut down without turning it, and never set it off the bolt's axis to make it drop.
- Each bolt is screwed by the arm on its half of the table, both arms at once when each has a bolt; a nut lying where its bolt's arm cannot reach is first stood in the middle of the table by the other arm (the card's handover).
- One fasten_all call runs for at most about 12 minutes of wall clock; a run_python call is stopped at 15 minutes and its result lost, so never put anything else in the same run_python call.

## Subgoals

### S1 Look at the table
Done when: you have, for each of the three colors, the nut's and the bolt's robo.locate results measured in two views (quality.views 2), the bolts' with top_z.
How:
- Call park(robo): both arms rise out of the head camera's view and each wrist camera looks at its half of the table.
- robo.locate("<color> nut") and robo.locate("<color> bolt") for each color you see (e.g. "red nut", "red bolt").
- nut_yaw: the yaw at which the open fingers meet two opposite flats of the nuts; 0 when two flats of a nut face left and right in the head image (all nuts stand alike).
Watch for:
- A bolt query answered with the nut of the same color (or the reverse): the bolt is the taller part, a hex base with a shank, standing in the row of bolts; pick the right candidate with hint= its head pixel.
- needs_second_view: robo.look_at(), then locate again; or call park(robo) again if an arm has moved.

### S2 Fasten the nuts
Done when: fasten_all returns ok True (all three done, both arms at the start pose); the episode then ends by itself.
How:
- fasten_all(robo, pairs=[{"name": "red", "nut": <red nut locate result>, "bolt": <red bolt locate result>}, ...], nut_yaw=<S1>), alone in its run_python call.
Watch for:
- paused → call it again in a new run_python call with the same pairs, bolt_top_z= and done= from the reply.
- not_done → look at the images and the reply's log: a pair failed before its nut was on its bolt → locate that nut and bolt again and call fasten_all for the pairs not done (done= the finished ones, bolt_top_z= from the reply). A nut on its bolt with fewer strokes (short) → call it for that pair again only if it is still loose on the thread.
- no_top → the fingertips did not find a bolt's top: locate that bolt again (two views) and call again.
- out_of_steps → stop; both arms are home.

### S3 Finish
- When fasten_all returned ok True, nothing is left; the episode ends by itself. Otherwise open both grippers fully and return both arms to the start pose (robo.home()).

## Done checklist

All items are needed for the full score.

- C1 Each of the three nuts is screwed down the thread of the bolt of its own color.
- C2 Every nut sits level on its bolt, centered on the shank, with the face that started on top still on top.
- C3 Both grippers are fully open.
- C4 Both arms are back at the start pose.
