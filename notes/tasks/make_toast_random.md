# make_toast_random

## Task card

Instruction: Pick up two slices of bread, place them into the toaster, and press the lever down.

Description: There is a basket containing multiple slices of bread and a toaster. The robot needs to pick up two slices one by one, place them into the toaster, and then press the lever down to start toasting.

Demo data source: Teleop / Random eval-only

| Score | Condition |
|---|---|
| 0 | No bread slice is inserted into a toaster slot. |
| 25 | One bread slice is inserted into a toaster slot and all bread axes satisfy the required orientation. |
| 50 | Two bread slices are inserted into the toaster slots and all bread axes satisfy the required orientation. |
| 100 | Both toaster slots are filled, exactly two bread slices remain on the shelf, the toaster control is pressed down, and the robot returns to origin. |

## Throughout

- The bread rack holds four slices standing on edge in a row. The toaster stands right of it; its two slots lie side by side, each running front to back. Its lever is a small tab that slides down a vertical slot in the middle of the toaster's end face toward the robot.
- One hand does a whole slice by itself: it takes the end slice of the row by its top edge, lifts it straight out, carries it over a slot and lowers it in. Use the right arm whenever it reaches the slice; a hand-over between the hands costs about 100 steps and often drops the slice. Only when every move of the right arm to the slice is refused, do that slice with the left arm.
- Take exactly two slices, one per slot; the other two stay standing in the rack. A slice lying flat anywhere spoils every score until it stands again.
- A held slice keeps its place in the fingers: the hand's yaw sets how the slice faces. Turn the yaw only with the slice lifted clear above the rack and the toaster.
- Steps: a slice about 120-200, the press about 60-100, home() at the end; the episode has 1400.
- Other objects stand around on the table: give every locate a hint pixel on the thing you mean.

## Subgoals

### S1 Measure the end slice, the toaster and the slots
Done when: you know the end slice's centre, top_z, grasp_yaw, height_m and length_m, the toaster's centre, top_z and size, and the two ends of each slot.
How:
- Look for bread only in the row of slices standing in the rack, and put locate's hint on a slice in the rack: the yellow books and cards on the table are not bread.
- The end slice is the one at the row's end nearest the toaster. `robo.locate("bread slice", hint=[u, v])` with a head pixel on it; after needs_second_view: `robo.look_at(arm="right")`, then the same locate again. Never pass a guessed height.
- The toaster: locate it by its look ("white box", "gray box", "white appliance"; "toaster" seldom finds it), also in two views. Its end face toward the robot lies half its depth nearer the robot than its centre (depth: length_m when yaw_deg is near ±90, else width_m).
- The slots: `robo.move("right", xyz=[toaster_x, toaster_y, toaster_top_z + 0.08], rpy=[25, 0, 0])`, `robo.obs()`, and in the right wrist image take the two ends of each slot's dark opening, on its centre line: `robo.point_at("right", u, v, z=toaster_top_z)["result"]["xyz"]`. A toaster with one wide well and a bar along its middle has a slot on each side of the bar. Then move the right arm up and back toward the robot, clear of the head camera's view of the rack.

### S2 Take the end slice
Done when: the right hand holds the end slice by its top edge, lifted so its lower edge is clear above the rack, and the other slices still stand.
How:
- Open the gripper to 0.45. Pointing straight down with the fingers closing across the slice's thickness: rpy [0, 0, grasp_yaw].
- Go 8 cm above the middle of the slice's top edge ([centre x, centre y, top_z + 0.08]), then straight down (path="line", speed 0.3) until the TCP is 2 cm below the top edge (z = top_z - 0.02).
- A way down that stops short (result off_target) met the slice's edge or the next slice: rise 1 cm, shift 3 mm along grasp_yaw's closing line toward the free end of the row, and go down again.
- Close (`robo.gripper("right", 0)`) and read the gap in `robo.status()`: about the slice's thickness (8-17 mm) is a grasp. Gap near 0: nothing held: open, rise, locate the slice again and retry. Over 18 mm: two slices or a crooked grip: open, rise 1 cm, move 3-5 mm toward the row's free end and close again.
- Lift straight up slowly (path="line", speed 0.3) by height_m + 3 cm. Read the gap again: near 0 means it slipped out: look where it went.

### S3 Put the slice into a slot
Done when: the slice stands down in its slot and the hand is open above it.
How:
- First slice into the slot farther from the rack, the second into the nearer one: carrying the second never passes over the first.
- Carry it high, speed 0.5: TCP z = toaster_top_z + height_m + 0.01 (its lower edge 3 cm above the toaster's top). On the way turn the yaw so the fingers close across the slot (the slot runs along y: yaw 0 or 180, the one nearer the current yaw).
- Over the slot's middle (the midpoint of its two ends), go straight down slowly (path="line", speed 0.3) until the slice's lower edge is 4 cm inside: TCP z = toaster_top_z + height_m - 0.06.
- A way down stopped 1.5 cm or more short met the toaster's top beside the slot: rise 2 cm, `robo.obs()`, take the slot's two ends again in the right wrist image, move over the new middle and go down again.
- Open to 0.6, rise until the fingertips are 2 cm above the slice's top edge, close, push the edge down 1.5 cm (path="line", speed 0.3), open fully and rise straight up 8 cm.
- Look (obs): the slice stands down in the slot. Standing on the toaster's top or leaning out: take it again by its top edge as in S2 and put it in again.

### S4 Press the lever, finish
Done when: the episode has ended.
How:
- Close the right gripper. Fingers pointing down and tipped toward the toaster: rpy [40, 0, 0].
- Fingertips in the middle of the end face toward the robot, 1.4 cm out from it: x = the toaster's centre x, y = the end face's y - 0.02 (TCP). Go there 3 cm above the toaster's top, then straight down slowly (path="line", speed 0.3) to 3 cm above the table (z = 0.795): the tab goes down with the fingertips; the lever stopping the push at the bottom of its slot (off_target) is expected.
- A push stopped less than 5 cm below the toaster's top met the toaster's wall above the tab: rise, come 1 cm nearer the robot and push again.
- Then push once more the same way 1.7 cm to the right of the middle, all the way down: a lever pushed only in its middle can stop short on the knob under its slot.
- Rise 5 cm, open both grippers, `robo.home()`. The episode ends by itself when both slots hold a slice, two slices stand in the rack, the lever is down and both arms are home.
- If the episode still runs after home() and 150 or more steps are left: press once more the same way, home() again, then `robo.done()` (once more when it answers confirm).

### When a slice drops
- A dropped slice is not lost: find it and measure it again. Still standing on edge: take it by its top edge as in S2. In a slot but leaning: take it by its top edge and lower it in again.
- Lying flat with over 400 steps left: try once to stand it up. Come to its edge nearest the robot with the hand level, pointing away from the robot and the fingers closing up and down (rpy [90, 90, 0], opening 0.45), the TCP at the slice's height and 1.5 cm in from the edge, close, lift 10 cm, then turn the hand to point down (rpy [0, 0, yaw]) so the slice hangs edge down below the fingers, and put it in as in S3. If that fails, press the lever and finish.

## Done checklist

All items are needed for the full score.

- C1 Each of the toaster's two slots holds one bread slice, standing down inside the slot.
- C2 All four bread slices stand on edge, the two in the toaster and the two in the rack; none lies flat.
- C3 Exactly two bread slices stand in the bread rack.
- C4 The toaster's lever tab is pressed down to the bottom of its slot.
- C5 Both grippers are open.
- C6 Both arms are back at the start pose.
