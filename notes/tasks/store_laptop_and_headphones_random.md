# store_laptop_and_headphones_random

## Task card

Instruction: Hang the headphones on the headphone stand, close the laptop, then place it into the vertical laptop stand.

Description: There is an open laptop on a laptop stand, a vertical laptop stand, a pair of headphones, and a headphone stand. The laptop opening angle is random but greater than 30 degrees. The robot needs to first hang the headphones on the headphone stand, then close the laptop, pick it up from the stand, and insert it into the vertical laptop stand.

Demo data source: Teleop / Random eval-only

| Score | Condition |
|---|---|
| 0 | Neither the headphones nor the laptop is stored correctly. |
| 20 | The headphones are placed on the stand: the headband bridge is close to the support cradle and aligned, with the gripper open. |
| 80 | The headphones are correctly placed on the stand, and the laptop is closed, vertically inserted into the laptop rack, and within the required range. |
| 100 | Both the headphones and laptop conditions are satisfied and the robot returns to origin. |

## Throughout

- Pieces: the headphones lying flat on the table, band away from the robot; the headphone stand at the far left, a post with a curved cradle on top; the open laptop on its black riser (the card's "laptop stand") in the middle; the vertical laptop stand on the right near the robot, a small base with a slot running roughly away from the robot.
- The hinge edge is the edge the lid turns about; at the start it is the laptop's edge away from the robot, the front edge the one toward it.
- Right after the headphones hang (S1) and before the laptop is touched: `stand = find_stand(robo)` (`from tools.store_laptop_and_headphones_random.find_stand import find_stand`) measures the vertical stand and its slot's line; the right wrist camera looks at it once (about 15 steps). Keep its reply for S4, and return the right arm to its start pose: left out over the table it hides the laptop from the head camera.
- Order: hang the headphones, shut the lid, then move the laptop into the vertical stand.
- The left arm hangs the headphones and pulls the laptop off its riser; the right arm shuts the lid, takes the laptop from the left hand and inserts it.
- Move one arm at a time except during a handover; the idle arm waits at its start pose with its gripper open.
- Once the headphones hang, keep both arms and the laptop clear of the headphone stand: they must still hang there at the end.
- A smooth run takes about 620-780 steps of the 800: no extra looks, and do not repeat a step that has worked. Without the headphones on their stand nothing scores, the laptop included.

## Subgoals

### S0 One call for the whole task
- First thing, with both arms at their start pose and nothing moved: `r = store_all(robo)` (`from tools.store_laptop_and_headphones_random.store_all import store_all`). It does S1-S5 with the tools below in that order, measuring as it goes. It takes about 600-790 of the episode's 800 steps: there are no steps for anything before it.
- `r["result"]["stage"]` done → everything is done, home() included. If the episode still runs: `robo.home()` once more, then `robo.done()`.
- stage hang → the headphones are not on the stand and the laptop is untouched: hang them as S1 says (error code right_side: hand them over first), then `store_all(robo, hang=False)` does the laptop.
- Any other stage → go on from that subgoal with the same tools: measure_open → S2 from its start; measure_shut → S2 from "measure the shut laptop"; pull → S3 (its Watch for has the way out for each error code); take → S3's take_over; insert → S4. `r["result"]` holds what the next tool needs: stand (find_stand's reply), open and shut (the laptop's locate results), taken (take_over's reply), and log (every tool call's ok and error code). Read `r["result"]["steps_left"]` first: do only what still fits.

### S1 Hang the headphones on the stand
Done when: the headphones hang on the stand, the middle of the band resting on the cradle and lined up with it, one cup on each side of the post, and the gripper has let go.
How:
- With both arms at their start pose and before anything else has moved: `h = hang_headphones(robo)` (`from tools.store_laptop_and_headphones_random.hang_headphones import hang_headphones`). It measures the headphones and the stand's base (a flat wooden board left of the middle, the post rising from it) itself; the left hand grips the left ear cup from above, lifts, rolls the wrist forward until the band stands up, comes in from in front of the stand below its curved top, lowers the band onto it, opens and backs out; both arms end where they stood. About 140-230 steps.
- ok True → look at the head image once: the band rests on the stand's top with a cup on each side of the post → go on to S2 at once.
- ok False with missed or lost → the hand is open and the headphones lie on the table: call `hang_headphones(robo)` once more. right_side → the headphones lie right of the left hand's reach and nothing moved: hand them over as written below. Any other failure, or a second one → hang them by hand as written below.
- By hand, left arm: grip the left ear cup from above, gripper pointing down, fingers closing across the cup from its outer shell to its cushion (rpy about [0, 0, 20]).
- Lift it and roll the wrist forward until the gripper points away from the robot and down (rpy about [55, -15, 25]): the headphones turn band up, the face that lay on top now toward the robot.
- Carry it above the stand, turn the wrist about vertical until the band lines up with the cradle's long side, bring the band's middle over the cradle, and lower until the band rests on it.
- Open, back the hand out toward the robot, and return the left arm to its start pose.
- When the headphones lie right of the table's middle, hand them over: the right arm grips the band just above the right cup from above (rpy about [20, 0, 0]), lifts it and rolls forward until the band stands up, and brings it left of the middle; the left gripper, pointing away from the robot, grips the band just above the left cup; the right arm opens and returns to its start pose; the left arm hangs it as above.
Watch for:
- Fingers close on nothing or the headphones slip while lifting → set them down and grip again.
- Headphones hanging skewed, off one side of the cradle or not seated after release → grip the left cup again, lift a little and lower them again lined up with the cradle.
- Headphones fallen → pick them up again as above.

### S2 Shut the laptop lid and draw the laptop out
Done when: the lid lies fully shut on the laptop's base, the laptop lies square with its front edge out past the riser's front, and the right arm is back at its start pose.
How:
- Measure the open laptop in two views: `lap = robo.locate("open laptop")`. It lies on the riser, about 7 cm above the table: a result whose bottom_z is at the table (about 19 cm square, 20 cm tall) holds the riser too, and one only 3-6 cm deep holds the lid alone. Locate again with other words ("silver laptop", "white laptop", "laptop computer", "laptop"), and from a wrist camera's view when no word gives it, until the result is about 16 cm by 16 cm, 12-13 cm tall, bottom_z well above the table; shut_lid refuses the other two.
- `r = shut_lid(robo, lap)` (`from tools.store_laptop_and_headphones_random.shut_lid import shut_lid`): the right hand's closed fingers push the lid over from behind its top edge, at the middle of its length, and press it shut. About 75 steps. The push can turn the laptop on the riser.
- Return the right arm to its start pose, then measure the shut laptop: `shut = robo.locate("closed white laptop")` (other words: "white laptop", "laptop"). Shut, it measures under 2 cm tall, about 18 cm by 12.5 cm. A result 4-7 cm tall, or under 11 cm deep, holds part of the riser too: point a wrist camera at the laptop from the other side (`robo.look_at`) and locate again.
- `d = shut_lid(robo, shut, first=r)`: it first checks the measurement against the depth worked out from the open laptop (bad_args when it holds part of the riser: measure again from a wrist camera's view). The riser is a plate on two legs, and no finger gets under the laptop's front edge until that edge reaches out past the plate. The open right hand comes down behind the laptop's farthest corner and pulls it toward the robot, square, until its front edge is at front_y. About 50 steps. When `d["result"]["drawn"]` is True, return the right arm to its start pose and locate the shut laptop again; with note "out" nothing moved and `shut` still holds.
Watch for:
- The laptop still measures tall → the lid is not shut: locate it as it lies and call shut_lid again.
- drawn False with note "no way" → the hand found no pose behind the far corner; go on, pull_laptop says blocked if the front edge lies too far back.

### S3 Pull the laptop off its riser and pass it to the right hand
Done when: the right gripper holds the shut laptop flat by its hinge edge in front of the robot, and the left arm has let go and is back at its start pose.
How:
- `pull_laptop(robo, shut)` (`from tools.store_laptop_and_headphones_random.pull_laptop import pull_laptop`): the left hand, level, fingers one above the other, pinches the front edge left of its middle, draws the laptop off the riser and holds it flat in front of the robot, pointing at the right arm. About 105 steps. A good pinch closes to about 0.7 cm (result gap).
- With the right arm at its start pose, `taken = take_over(robo, "left")` (`from tools.store_laptop_and_headphones_random.take_over import take_over`): it measures how the laptop lies in the left hand, the right hand pinches the middle of the hinge edge deep, the left hand lets go only when the right hand's grip holds, and backs out 4 cm. Do not pass it by hand: a right hand that holds only the rim loses the laptop as soon as its wrist turns.
- After ok, return the left arm to its start pose.
Watch for:
- pull_laptop returns blocked → the front edge does not reach out past the riser: return the left arm to its start pose, `shut_lid(robo, shut)` (without first it draws the shut laptop 3 cm further), locate the laptop again and call pull_laptop again.
- pull_laptop returns missed or lost → locate the laptop where it lies now and call it again; a gap near 2.5 cm means the riser's plate was in the grip too: draw the laptop out first as above.
- take_over returns approach, reach or missed → the left hand still holds the laptop: call again. shallow → its message says which hand holds it; set it down flat near the middle and take it by its front edge again. lost → find it in the head image and take it by an edge again.

### S4 Insert the laptop into the vertical stand
Done when: the laptop stands upright in the vertical stand's slot, hinge edge on top, and the right gripper has let go.
How:
- `insert_laptop(robo, "right", stand, taken)` (`from tools.store_laptop_and_headphones_random.insert_laptop import insert_laptop`): stand = find_stand's reply from the start of the episode, taken = take_over's reply. The right wrist turns down until the laptop hangs upright below the fingers along the slot, carries it over the slot's middle, lowers it slowly to the slot's bottom, opens and rises. About 95 steps.
- Return the right arm to its start pose.
Watch for:
- insert_laptop returns rim → the laptop rests on the stand's rim, still held 2 cm above it: look at the right wrist image, and call again with slot = two points [x, y, z] along the slot from `robo.point_at`.
- Laptop not fully down after release → close the gripper, press down on its top edge, then open.

### S5 Finish
- Open both grippers fully, then return both arms to the start pose without touching the headphone stand or the laptop.

## Done checklist

All items are needed for the full score.

- C1 The headphones hang on the headphone stand, the middle of the band resting on the cradle and lined up with it, one cup on each side of the post.
- C2 The laptop's lid is fully shut.
- C3 The laptop stands upright in the vertical laptop stand's slot, hinge edge on top and the opposite edge down in the slot.
- C4 Both grippers are open.
- C5 Both arms are back at the start pose.
