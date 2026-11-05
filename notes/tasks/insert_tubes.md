# insert_tubes

## Task card

Instruction: Insert the three tubes into the rack one by one.

Description: There is a tube rack and three tubes. The robot needs to pick up each tube in sequence and insert all tubes into the rack.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | No tube is inserted into a slot. |
| 20 | Any one tube is inside the slot, inserted to the required depth, upright, and the gripper is open. |
| 40 | Any two tubes are inserted correctly. |
| 100 | All three tubes are inserted correctly and the robot returns to origin. |

## Throughout

- One tool does the task: call insert_all(robo) right at the start, both arms at the start pose. It measures the rack's holes and the tubes itself, plans every move with robo's planner, inserts the tubes and brings both arms back; the episode ends by itself when all three are in and both arms are back.
- Steps are the limit. One tube costs one arm well over a hundred steps (two quarter turns of the wrist, the way down into the hole, closing and opening): three in a row by one arm do not fit with the way back, so both arms work at once (move_both, and robo.gripper("both", value) closes or opens both grippers in the same steps). Move at full speed except the last way down into a hole.
- Each arm picks the tubes on its side of the table; neither arm reaches a tube lying on the other side. When all three lie on one side, one arm alone runs out of steps: that arm puts one tube down on the table near the middle for the other arm, and both insert at once (insert_all does this).
- Use the rack's near row. Fill its middle hole first, while nothing stands beside it, then the two end holes, each by the arm on that side: the hand then reaches each hole from the side where no tube stands. The rack's outline does not tell where the holes are; find_holes and insert_all measure them in the images.
- The fingers reach well back from the grip: a hand that came down beside a tube already in the rack, with its fingers over that tube, sat on the tube's cap and never got lower, and the tube it held tipped on the plate. Keep the whole hand, fingers included, clear of standing tubes all the way down.
- Grasp a lying tube from above, the fingers across it a little towards the cap from its middle, the cap ahead of the hand; turning the hand to horizontal then stands it up cap on top. A tube gripped just below its cap tipped in the fingers as the hand turned, and its tip missed the hole; locate's length of a tube varies, so keep the grip nearer the middle than the cap.
- Upright in the hand, the tube's tip hangs a few millimetres ahead of the hand (the tube lay with its cap end raised); aim the tip, not the hand, at the hole.
- Turn the hand upright while carrying the tube towards the rack, after lifting it clear of the table: in place, far from the robot, the turn hit the table or was refused.
- Go down into the hole straight and at half speed until the hand stops: the tip then rests on the rack's base. A hand that stops high has the tip on the plate beside the hole: lift a little, shift a few millimetres and go down again.
- A carried tube's tip stays above the plate and clear of the tubes already in the rack.
- Task tools: `from tools.insert_tubes.insert_all import insert_all`; `from tools.insert_tubes.find_holes import find_holes`.

## Subgoals

### S1 Insert the tubes
Done when: the episode ends, or insert_all returned.
How:
- r = insert_all(robo) before anything else moves; print r["ok"], r["error"] and r["result"] (phase, filled, unsure, missed, steps).
- Error steps_short → the tubes already in stay counted and both arms are back: nothing more fits; stop.
- A hand that stops high over a hole again and again at the same height is resting on something, not missing the hole: look at the images before trying more shifts.
- Error no_holes → the message says why. An arm in the head camera's view → both arms to the start pose; no wrist view of the plate → robo.look_at the rack with one arm (the head camera still sees the rack); then call insert_all again.
- Error no_route, refused, or ok True while the episode goes on → S2.
Watch for:
- Error no_tubes → locate the tubes yourself ("white tube with orange cap") and look at the head image: a tube still lying on the table → S2.

### S2 Finish what insert_all left
Done when: all three tubes stand in the rack and both arms are back at the start pose, or the steps do not allow another tube.
How:
- Look at the head and wrist images first: which holes hold a tube, which tubes still lie on the table, where the arms are.
- Arms back at the start pose, then call insert_all(robo, holes=r["result"]["holes"], filled=r["result"]["filled"]) again: it measures the tubes still lying and inserts them.
- A hole in result "unsure" (the hand stopped high there) → look at it in the images: a tube resting on the plate beside the hole or leaning → grasp it across its body from the side with the hand horizontal, lift it clear, centre it over the hole and go down again as in Throughout, then open and back out.
- By hand, only when insert_all cannot do it: as in Throughout, with the holes from find_holes (measured while nothing blocks the head camera's view of the rack), checking before each tube that the steps left cover it and the way back.
Watch for:
- Tube comes up cap down → lay it back on the table and grasp it again with the hand turned the other way round.
- Fingers close on nothing → open and grasp again.
- Tube fallen onto the table or the rack → pick it up again as a lying tube.
- Not enough steps for a whole tube → open both grippers and bring both arms back with the tubes already in.

### S3 Finish
- Open both grippers fully, then bring both arms back to the start pose (insert_all does this itself).

## Done checklist

All items are needed for the full score.

- C1 Each of the three tubes stands in its own hole of the rack.
- C2 Every tube in the rack is upright, cap on top and conical tip down.
- C3 Every tube is pushed down through the rack until its tip rests on the rack's base plate.
- C4 Both grippers are open.
- C5 Both arms are back at the start pose.
