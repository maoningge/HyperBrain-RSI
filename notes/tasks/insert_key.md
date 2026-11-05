# insert_key

## Task card

Instruction: Pick up the key, hand it over to the other hand, insert it into the keyhole, then turn it.

Description: There is a key and a keyhole on the table. The robot needs to pick up the key, hand it over to the other hand for pose adjustment, insert it accurately into the keyhole, and then turn it.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | The key is not lifted. |
| 15 | The key is lifted at least 5 cm. |
| 100 | The key is inserted deep enough into the slot, aligned closely in x/y, kept upright, and successfully turned after insertion. |

## Throughout

- One tool does the task: locate the key and the keyhole block from the start pose, then call insert_key(robo, key, slot) at once. It plans the route with robo's planner, picks the key up with one hand, hands it to the other, measures the keyhole with the wrist camera, inserts the key and turns it. Steps are short for this task: spend none before the call.
- One hand picks the key up and hands it to the other hand; that hand inserts and turns it in the keyhole block (normally the hand on the key's side gives and the other hand, on the block's side, takes; when the block stands on the key's side too, the planner picks which hand reaches across).
- The key is flat: a round bow with a hole at one end, a straight shaft, and two teeth sticking out to one side of the shaft near its tip.
- The keyhole block is a round drum; the keyhole at the centre of its top is a small round hole with a straight slit running from it, roughly toward the robot's right.
- The key goes in tip down and bow on top, standing straight, its flat along the slit and its teeth toward the slit's end on the robot's right; then it is turned 60° clockwise seen from above.
- The shaft goes into the keyhole's round end and the teeth into the slit; the key turns about the round end's centre only. Aim the key at the round end, not at the middle of the whole keyhole.
- The key must be lined up with the slit very closely to go in: measure the keyhole from close above with the taking hand's wrist camera, never from the head camera. A key turned a few degrees off the slit, or with its tip a little off the round end, stands on the top and does not go in.
- The handover: the giving hand grips the shaft a little short of its middle, from above and as low as a grasp from above goes; the taking hand comes in horizontally along the shaft from the bow's side, fingers closing up-down across the bow a little beyond its centre, toward its rim. Hands that grip closer together along the key leave each other no room: when the taking hand's fingers came in between the giving hand's fingers the key was knocked out.
- The giving hand lets go only once the taking hand holds the key: read the gap after closing. A taking hand that closed on nothing opens halfway and closes again a little further along the key, while the giving hand keeps its grip.
- Lift the key slowly at first, straight up: a fast start from the table swung the bow down between the giving hand's fingers until the key hung nearly upright, and the taking hand then knocked it out.
- The taking hand turns the key down to the block slowly and on its own; the giving hand moves in a move of its own. The key fell when both hands moved together at full speed while the key was turned down.
- A key pushed down onto the block's top or a tooth resting on it does not go in: the key slides up between the fingers. Lower it into the keyhole in small steps and check after each: the bow rose toward the palm in the wrist image, the gripper reading fell, or the hand stopped above its target all mean blocked. Never push it down in one long move.
- One try seldom does it: when a key pushed in and turned does not end the episode, turn it back, lift it out and insert it again turned or shifted very slightly from the measured keyhole, as long as the steps left cover a whole try.
- Task tools: `from tools.insert_key.insert_key import insert_key`.

## Subgoals

### S1 Locate the key and the block
Done when: robo.locate has been called for the key and for the keyhole block from the start pose.
How:
- key = robo.locate("small white key"); slot = robo.locate("brown round keyhole drum").
- A result with error needs_second_view is fine: pass it to the tool as it is. Do not move a camera for a second view: the tool measures both with the wrist cameras on its way.
Watch for:
- not_found or ambiguous → call again with other words or hint= a head-image pixel on the object.

### S2 Insert and turn the key
Done when: the episode ends (it ends the moment the key counts as inserted and turned).
How:
- r = insert_key(robo, key, slot).
- Error missed_key → locate the key again and call insert_key again.
- Error no_route → both arms to the start pose and call again; if it still fails, do it by hand (S3).
- Error not_seen → look at the images (result "phase" says what was not found), then finish by hand (S3) from where the arms are.
- Error refused with the giving hand still holding the key (the taking hand closed on nothing at every try) → S3 from the handover: open the taking hand, look at the images, bring it in again along the key and close it.
- Error dropped, refused or not_inserted → look at the images: the key held over the block by the taking hand → S3 from its insertion part; the key on the table → pick it up again as in S3.
Watch for:
- The key lifted at least once already keeps the partial score: never put it back on the table without need.
- Fewer steps left than any move needs (a gripper command alone takes up to ten): the steps have run out. Record the checklist and give your final report without further calls; calling status() again changes nothing.

### S3 By hand, only when the tool stopped early
Done when: the episode ends.
How:
- Pick the key up from above, fingers across the shaft a little short of its middle, gripper pointing straight down and as low as it goes; lift it straight up slowly, well clear of the table.
- Carry it level to the middle of the table, turning the wrist a quarter turn so the bow points at the other hand (the right hand clockwise seen from above, the left counter-clockwise). Bring the other hand in horizontally from the bow's side, pointing along the shaft toward the tip, fingers closing up-down across the bow a little beyond its centre; close it, check its gap, then open the giving hand and lift it straight up.
- Turn the taking hand to point straight down (the key hangs tip down) in a slow move of its own.
- Measure the keyhole in the taking hand's wrist image before lowering: robo.point_at on the round end's centre and on the slit's far end (keep only triangulated results at the same height: that is the top's height); the slit runs from the first point to the second. Turn the hand about the vertical until the key's flat lies along that line, fingers across the slit and teeth toward the slit's end, and hold the tip just above the round end (the tip hangs straight below the fingers only if the key did not slip in them: look).
- Lower the key a little at a time, looking at the wrist image after each step; once it is in, push it down until only the bow stands above the block.
- Without lifting, turn the wrist 60° clockwise seen from above (relative yaw −60), keeping the gripper pointing straight down and the key held.
Watch for:
- The key slid up between the fingers (the bow rose toward the palm in the wrist image, or the gripper reading fell) → it is blocked: lift a little, turn or shift it very slightly, and lower again.
- Turned without the episode ending → turn back, lift it out and insert it again turned or shifted very slightly.
- Key dropped → pick it up again from the table.

## Done checklist

All items are needed for the full score.

- C1 The key's tip end is pushed into the keyhole, centred in it, until only the bow stands above the block.
- C2 The key stands straight upright with its bow on top.
- C3 The key in the keyhole is turned 60° clockwise, seen from above, from the heading at which its flat entered the slit.
