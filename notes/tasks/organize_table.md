# organize_table

## Task card

Instruction: Place the mouse on the mouse pad, push the keyboard into the frame, put the figurine on the stand, place the alarm clock on the drawer, then open the drawer and put all remaining miscellaneous items inside.

Description: There are a computer, a keyboard, a mouse, an alarm clock, a cartoon figurine, three miscellaneous items, and a drawer. The robot needs to organize the table by placing the mouse on the mouse pad, pushing the keyboard into the frame, putting the figurine on the stand, placing the alarm clock on top of the drawer, opening the drawer, and putting all remaining miscellaneous items into it.

Demo data source: Teleop

| Score | Condition |
|---|---|
| 0 | No target item is organized correctly. |
| 25 | Any one target item is organized correctly: mouse on mouse pad, keyboard in the frame, figurine on its stand, or alarm clock on the drawer, with the gripper open. |
| 50 | Any two target items are organized correctly. |
| 75 | Any three target items are organized correctly. |
| 100 | All four target items are organized correctly and the robot returns to origin. |

## Throughout

- Targets: the stand is the small grey square on the table between the drawer and the monitor; the frame is the thin white outline on the table behind the keyboard; the mouse pad is the black pad on the right.
- There are no miscellaneous items on the table, so nothing goes into the drawer; leave the drawer closed.
- The task tools do the work: survey measures everything once, place_item puts the mouse or the clock where it goes in one call, check_items says what is still wrong; the keyboard you push yourself (S3) and the figurine you place by hand (S4). They plan each item's whole chain with robo's planner before anything moves, pass high over the other items, set each item down until it nearly rests and open, and move fast empty-handed and a little slower holding an item; for this task that overrides the robo reference's advice to carry slowly.
- Import them with: from tools.organize_table.survey import survey; from tools.organize_table.place_item import place_item; from tools.organize_table.check_items import check_items.
- Do not use look_at: the parked arms already give every item two views. Near the figurine move only as S4 says: a hand passing low beside it knocks it over.
- Do not turn the mouse: it already points the right way.
- A placed item counts once both grippers are open; the tools leave both open. Never leave a hand closed.
- A smooth run takes about 530-650 steps; check_items and fixes use the rest. place_item starts nothing it cannot finish while the steps for robo.home() stay.

## Subgoals

### S1 Look once
Done when: you hold survey's result with all of clock, figurine, mouse, keyboard, drawer, pad, stand and frame.
How:
- s = survey(robo): both arms go to their look pose (out of the head camera's view) and every item is measured.
- Look at the images (robo.obs()). An item in s["result"]["missing"]: locate it yourself with other words (a hint pixel from the head image) and put the locate result into s["result"]["items"][name] (keep its "text").

### S2 Mouse and clock
Done when: the mouse lies on the pad, the clock stands on the drawer top, and both grippers are open.
How:
- In one program, one call each, in this order: place_item(robo, "mouse", s), place_item(robo, "clock", s). Check r["ok"] after each and stop the program at the first failure.
- When the figurine stands in the way of the clock (between the clock and the drawer), do the figurine (S4) first.
Watch for:
- missed, dropped or move_failed → survey(robo, park=False) and call place_item again with the new result.
- no_plan → survey(robo, park=False) and call again; if it fails again, do the other items first and come back to it.
- no_budget → robo.home() right away.

### S3 Keyboard
Done when: the keyboard lies square over the frame, the outline hidden under it all around.
How:
- Push it yourself, one hand at a time, after the mouse and the clock (do not call push_keyboard: its two-hand push turns the keyboard). Gripper closed, fingertips 1-2 cm above the table beside the edge you push, a straight line (path="line") toward the frame, at most 5 cm a push. After every push locate the keyboard again and aim the next push from that reading. A push on the middle of an edge slides it, a push near an end turns it.
- Stop when its middle is within 1.5 cm of the frame's middle and it lies square, or when 260 steps are left: then go on to the figurine.
- Keep the hands clear of the figurine where it stands at the start.

### S4 Figurine, last, by hand
Done when: the figurine stands upright on the stand, and both grippers are open.
How (the left hand, with robo.move and robo.gripper; place_item is not used for the figurine; about 120 steps: start no later than with 260 steps left, also when the keyboard is not square yet):
- Where it stands: locate its round base ("round black base of the figurine", a hint pixel on it in the head image). Readings of the whole figure are up to 7 cm off (its arms and fists); the base is where it stands. Grip point: the base's centre, z = table + 0.055 (its legs or base column: heavy and thick there, it stays upright in the fingers; a grip higher up slides out).
- Grip: gripper open, hand pointing away from the robot and tipped down 25-30 deg from level: rpy [60, 0, yaw], yaw 0 (turn it at most 30 deg toward the figurine). First 10 cm behind the grip point (toward the robot) at the grip height, path="auto"; look at the left wrist image: the legs between the fingers, else correct sideways; then path="line" in to the grip point, gripper 0.
- Carry: straight up 2 cm (line, speed 0.5), then at that height, hand as it is, speed 0.5, to 10 cm in front of the stand's centre (toward the robot), then line in until the TCP is above the stand's centre. The stand is beside the drawer cabinet's side panel: come in from the front, never from the cabinet's side.
- Set down: line down until the TCP is 0.005 above its grip height, gripper 1, back out 10 cm along the way in (line), then up 10 cm.
- Look in the head image: upright with the grey square hidden under it is done. Do not grip it again because of a locate reading: a tall figure's reading by the stand is up to 7 cm off.
Watch for:
- The fingers closed on nothing (gap about 0) → open, locate the base again, and go in again from 10 cm behind.
- It tipped over in the fingers or on the way → set it down where it is, open, and stand it up only if 150 steps are left; else robo.home().
- A move refused (unreachable, collision, no_line) → turn yaw by 15-30 deg toward the figurine or the stand, or come in from 5 cm higher; keep the hand tipped as it is.

### S5 Check and finish
- c = check_items(robo, s): for each name in c["result"]["todo"], fix it while steps allow: the mouse or the clock with place_item, passing c["result"]["scene"] as scene; the keyboard with your own short pushes; the figurine as in S4 (judge it in the head image).
- Then robo.home(). The episode ends by itself once all four are right and both arms are back; if it goes on after robo.home(), run check_items once more and fix what it reports, or stop.

## Done checklist

All items are needed for the full score.

- C1 The mouse lies on the mouse pad with its buttons pointing away from the robot.
- C2 The keyboard lies flat and square over the frame, hiding the frame's outline.
- C3 The figurine stands upright on the stand, with the grey square under the middle of its base.
- C4 The alarm clock stands upright on the top of the drawer.
- C5 Both grippers are open and touch none of the items.
- C6 Both arms are back at the start pose.
