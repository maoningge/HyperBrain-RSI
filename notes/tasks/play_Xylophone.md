# play_Xylophone

## Task card

Instruction: Pick up the mallet and strike all xylophone keys from left to right.

Description: There is a xylophone and a mallet. The robot needs to pick up the mallet with one hand and strike all the xylophone keys from left to right.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | The full left-to-right strike sequence is not completed. |
| 100 | The mallet tip hits all xylophone keys from left to right, and after each hit the mallet is lifted by at least 0.025 m. |

## Throughout

- One hand picks up the mallet and strikes all eight keys, with no hand-over. grab_mallet() lets robo's planner choose that hand, the grasp and the strike orientation for this mallet and xylophone. Only if it finds none (no_plan): the right hand lifts the mallet, sets it down nearer the middle of the table, and grab_mallet takes it from there.
- Left to right is as seen from the robot: the first key is the longest one at the robot's left, the last is the shortest one at its right.
- A strike counts already while the head comes down onto the key, a few centimetres above it, and the lift after it counts only from the height where the strike counted: lift the head far above the keys after every strike and never slide it from key to key. strike() does both.
- Measure the keys once with key_row() while nothing hides the xylophone from the head camera; strike() then aims every key in the head image.
- Grip the handle low and near its free end, fingers across it: fingers that close high on the thin handle let the mallet pivot, the head stays on the table and the mallet falls out when the wrist turns. Turn the wrist with the mallet slowly and by at most 60 degrees per move. grab_mallet does both and checks the grip by the gripper gap.
- A gripper gap near zero means the mallet is gone: pick it up again with grab_mallet before striking on. strike() checks the gap before every key and stops; never strike with an empty hand.
- Only the head touches the keys: the hand stays nearer the robot than the xylophone, the mallet reaching forward onto the keys.
- The episode ends by itself the moment the last key counts; there is no return to the start pose.
- Task tools: `from tools.play_Xylophone.key_row import key_row`; `from tools.play_Xylophone.grab_mallet import grab_mallet`; `from tools.play_Xylophone.strike import strike`.

## Subgoals

### S1 Measure the keys
Done when: key_row() returned the eight key centres.
How:
- Call keys = key_row(robo) at the start, both arms at the start pose; it costs no steps.
Watch for:
- Error bad_row → look at the head image and call key_row(robo, first_uv=..., last_uv=...) with the pixels of the leftmost and rightmost key centres.

### S2 Pick up the mallet
Done when: grab_mallet() returned ok: the mallet is held above the keys, turned to the strike orientation.
How:
- Call g = grab_mallet(robo, keys) right after key_row, both arms still at the start pose. It measures the mallet in the head image, plans with robo's planner, grasps, lifts a little to check the grip (grasping once more if the handle is not held), lifts above the keys and turns the wrist.
Watch for:
- head_not_found or not_found → look at the head image; call again with head_uv= the mallet head's pixel, or after moving the arm that hides the mallet out of the head camera's view.
- mallet_dropped → call grab_mallet(robo, keys) again: it measures where the mallet now lies.
- grasp_failed → look at the images and pick it up by hand as grab_mallet does: gripper pointing down, fingers across the handle about four fifths of the way from the head to the handle's end, the TCP as low as robo allows for a top-down grasp on the table; lift a little and check the gap; lift above the keys; turn at speed 0.5, at most 60 degrees per move, until the head points away from the robot and towards the other hand's side; then call strike without offset.

### S3 Strike the eight keys from left to right
Done when: the episode ends (the last key counted).
How:
- Call strike(robo, g["result"]["arm"], keys, rpy=g["result"]["rpy"], offset=g["result"]["offset"]).
- ok False → do what the error says, then call strike again with first=result["next"] (and the rpy and offset of the latest grab_mallet).
- ok True and the episode has not ended → a strike did not count: call strike again from the first key in result["unsure"] (from key 0 when that list is empty) while steps last.
Watch for:
- Error mallet_dropped → g = grab_mallet(robo, keys), then strike from result["next"].
- Error head_lost → look at the head image. Mallet still in the fingers with the head ahead (only hidden or not recognised) → strike again from result["next"]. Mallet hanging or turned in the fingers → lower it onto the table, open, g = grab_mallet(robo, keys), then strike from the first of the keys where the head was not seen.
- Error collision naming the other arm, or unreachable → move the other arm up and back towards its base, then call strike again with first=result["next"].
- Error head_not_found → bring the head into the head camera's view above the xylophone's near edge, the hand not hiding it, and call again.

## Done checklist

All items are needed for the full score.

- C1 The mallet head has come down onto each of the eight xylophone keys in turn, from the leftmost to the rightmost, with none skipped.
- C2 After every strike the mallet head was lifted far above the keys before it moved on.
