# match_and_pick_from_conveyor

## Task card

Instruction: Remember the first object on the conveyor, then pick the matching object when it appears again.

Description: An object first appears on the conveyor and is carried away. The robot needs to remember this object, observe the following objects on the conveyor, and pick the one that matches the first object.

Demo data source: Teleop

| Score | Condition |
|---|---|
| 0 | The matching target object is not lifted high enough. |
| 100 | The matching target object is lifted at least 10 cm. |

## Throughout

- The belt carries everything from the robot's left to its right (left to right in the head image) without stopping; it moves only while steps run, so think as long as needed between actions.
- The first object starts on the belt in front of the right arm and rides out of view to the right. It is only the reference: lifting it scores nothing.
- After it has gone, four objects enter at the left edge of the head image one after another. Exactly one is the same item as the first (same shape and colors); the other three are different kinds of items.
- The match passes the left arm first, then the right arm, once each; after the right arm it is gone. That, not the step limit, is the deadline.
- The grasp is one call of catch (`from tools.match_and_pick_from_conveyor.catch import catch`): it picks a spot on the match's path that the arm reaches in time, waits there open, closes on the match as it arrives and lifts it. The belt's speed comes from belt_speed (`from tools.match_and_pick_from_conveyor.belt_speed import belt_speed`). Do not grasp the moving match by hand.
- One arm at a time; the other arm stays at the start pose.
- The episode ends by itself the moment the match is lifted high enough: no release and no return to the start pose in this task, and never open the gripper while it holds the match.

## Subgoals

### S1 Remember the first object and measure the belt
Done when: you have described the first object in words that locate can use (kind, colors, shape), kept the start images, and have the belt's travel per step.
How:
- In the first obs() it stands on the belt in front of the right arm; the right wrist image shows it up close.
- Write down what it is and how it looks; compare later against the start head and right wrist images.
- locate it while the right wrist sees it up close and keep its height_m (quality height_source "measured"): the match is the same item, so this is the match's height too.
- belt_speed(robo, "<its words>", height=that height) while it rides away: result belt_v is the belt's travel per step. Leave it alone.
Watch for:
- belt_speed not_found → call it again with hint= a head pixel on the object.

### S2 Spot the match
Done when: the match is named in the head image and locate finds it with your words.
How:
- Keep both arms at the start pose while waiting: they leave the belt in view.
- Wait in short chunks (e.g. wait(25)) and obs() after each until objects come in from the left.
- Compare each newcomer with the kept start images; name the match only when kind, shape and colors all agree.
- Call catch as soon as the match is named: every step of waiting brings it closer to the arms.
Watch for:
- Match hidden behind another object or cut by the image edge → wait a few steps and look again before deciding.
- Several newcomers fit your words → pass hint= a head pixel on the match.

### S3 Catch it and lift it
Done when: the match hangs in the gripper well above the belt (the episode then ends by itself).
How:
- catch(robo, "left", "<the match's words>", belt_v, height=the first object's height) while the match is still upstream of the left arm (left half of the head image); otherwise catch(robo, "right", ...) the same way.
- ok True → look at the holding arm's wrist image: it should show the match between the fingers.
- A low bowl or plate (under 5 cm) wider than the open fingers: catch grips it by its wall nearest the robot, one finger inside, so the wrist image shows that wall between the fingers, and lifts it 15 cm slowly (it hangs tilted from a wall grip). A tall object is gripped across its middle.
Watch for:
- ok False with missed, dropped, too_late or unreachable on the left → catch(robo, "right", ...) at once, while the match has not yet passed the right arm.
- ok True but the episode still runs → the held item is not lifted enough or not the match: lift it higher with a relative move; if it is not the match, open the gripper away from the match's path and catch the match with the other arm.
- Match knocked over or pushed → catch it again as it now lies, with the arm it has not passed yet.

## Done checklist

All items are needed for the full score.

- C1 The object in the gripper is the same item as the first object, and it is the later copy that came along the belt, not the first object itself.
- C2 That object is lifted clear of the belt, well above where it rode.
