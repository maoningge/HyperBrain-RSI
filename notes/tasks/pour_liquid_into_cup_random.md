# pour_liquid_into_cup_random

## Task card

Instruction: Pour the liquid from the bottle into the cup.

Description: There is a bottle containing liquid and a cup. The robot needs to pick up the bottle and pour the liquid into the cup.

Demo data source: Teleop / Random eval-only

| Score | Condition |
|---|---|
| 0 | The liquid is not successfully poured into the cup. |
| 100 | The cup contains the required amount of liquid and the bottle is upright. |

## Throughout

- Make the whole pour with one call: `r = pour(robo, bottle, cup, handle=handle)` (`from tools.pour_liquid_into_cup_random.pour import pour`). It measures again what only the head camera saw, picks the arm and the way with robo's planner first (no steps), grips the bottle's neck, stands it beside the cup, tips it so the mouth goes over the cup only once the body is above the rim, holds it while the liquid runs out (60-120 steps, as many as the steps left allow) and turns it upright the same way back: the pour is judged when the bottle passes upright, and the episode ends by itself when it counts. One pour takes about 330-390 of the 400 steps: there is no time for a second one.
- Measure before any arm moves, then call pour at once: do not move the arms, call look_at or open and close the grippers yourself.
- Pass locate's replies as they are, also when they say needs_second_view: the tool measures again with a wrist camera. Never guess a height= for the bottle or the cup: a one-camera guess is off by centimetres, and a bottle gripped on a guess slips out or knocks the cup.
- Liquid on the table cannot be taken back; a tipped cup spills.
- Other objects (bottles, cans, a kettle) may stand on the table: locate the bottle and the cup with their head pixels (hint=) so locate does not take another object, and when a tall object stands between the bottle and the cup pass pour(..., over=its top_z): the bottle is carried with its bottom above it.

## Subgoals

### S1 Measure the bottle and the cup
Done when: the bottle's and the cup's locate replies are kept and the handle's side is known.
How:
- Locate the bottle by its colour ("white bottle", "red bottle", ...) and the cup ("red cup", "white mug", ...), with hint= (its head pixel) when other objects look alike.
- In the head image, see which way the cup's handle sticks out: handle="left" (towards -x), "right" (towards +x), or None (no handle, e.g. a goblet). The tool pours from the other side.

### S2 Pour
Done when: the episode has ended (the pour counted), or pour has returned.
How:
- `r = pour(robo, bottle, cup, handle=handle)`.
Watch for:
- error needs_view: the tool could not measure the bottle or the cup in two views; nothing was gripped. Locate it again with its head pixel and call pour again.
- error no_route: no arm can make the whole pour from where the arms are: robo.home(), then call pour again.
- error missed: the fingers closed beside the neck or the bottle slipped out. Locate it again and call pour with the new reply.
- error refused with phase rise, lift, carry, tip, drain or upright: the bottle is in the hand. Look (obs); if it is tipped, turn it upright with a slow move (rpy [90, 0, the yaw it has]): that passes upright and is judged.
- ok True and ended False: the pour did not count; there are no steps for another. Call robo.done() to end the episode.

## Done checklist

All items are needed for the full score.

- C1 Nearly all of the liquid that left the bottle is inside the cup, with none of it on the table or on the outside of the cup.
- C2 The bottle has turned back upright after the pour and is nearly empty.
