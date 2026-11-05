# plug_in_charger

## Task card

Instruction: Plug the charger into the power strip.

Description: There is a charger plug and a power strip. The robot needs to pick up the charger plug and insert it into the power strip.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | The charger is not fully plugged into the socket. |
| 100 | The charger is inside the socket, inserted to the required depth, upright, and the robot returns to origin. |

## Throughout

- One tool does the task: locate the strip and the charger, then call plug_charger(robo, charger, strip) once. It plans the route with robo's planner (which arm plugs it in, whether the other arm first sets the charger down near the middle of the table), measures the slots and the charger with a wrist camera from right above, grips the charger, turns it upright over the slots, checks where it hangs from the port opening on its top end, finds the slots with short probes, lets go and sends both arms home.
- The prongs must go into one pair of parallel slots, and the slots are only a little wider than the prongs: aim at the slots measured in a close top-down wrist view, not at the strip's centre and not at a point picked in the head image. A charger set down with its prongs on the strip's top falls over when let go.
- Nothing slides into the slots by itself: the fingers hold the charger by friction. Pressing down on a charger whose prongs stand on the strip's top stops the hand short of where it was sent and slides the charger up between the fingers (the wrist camera, which moves with the fingers, sees it shift). A probe that reaches its height without either has the prongs in the slots; never lift a charger whose push met little resistance: it is in.
- Grip the lying charger from above across its width, a little in from the port end, at the middle of its thickness (where the prongs are), with the gripper tipped back towards the robot; a quarter turn of the wrist about the closing axis then hangs it straight down, prongs down, with the gripper pointing forward. Gripped any other way it hangs tilted or off to one side.
- The fingers centre the charger along the closing axis, the direction in which the slots leave the least room. Across the strip it hangs wherever the grip put it, which depends on how high its prongs were when it lay on the table; when locate could not measure its top, that height is only a guess. The port opening on its top end lies right above the prongs, so the tool fits the guess to where the wrist camera sees the opening before probing: a charger located with needs_second_view is fine.
- Steps are tight: about 220 for a run with one arm, about 320 with the table handover, and each probe costs about 8. Keep about 60 for letting go and going home. Every extra call of the tool or manual detour costs steps the probes need; a second call skips the strip views.
- Task tools: `from tools.plug_in_charger.plug_charger import plug_charger`.

## Subgoals

### S1 Locate the strip and the charger
Done when: robo.locate gave the power strip's center_xyz, yaw_deg, top_z, length_m and width_m, and the charger's center_xyz or approx_xy.
How:
- strip = robo.locate("white power strip"); charger = robo.locate("white charger", hint=[u, v]) with a head pixel on the small charger: without a hint locate may return the strip for it (same colour, the strip is bigger).
- A charger result with error needs_second_view is fine as it is: pass it on; the tool views the charger from above itself. Do not move an arm to help locate: an arm above the charger hides it from the head camera and locate fails.
Watch for:
- A charger result with the strip's length and centre: locate the charger again with hint= (the tool refuses it with bad_arguments, costing no steps).

### S2 Plug it in
Done when: the episode ends (the tool returns ok True).
How:
- r = plug_charger(robo, charger, strip, text="white charger").
- r["result"] has the route, the strip's measured top height and target, the charger's measurement, the correction found at the port end and every probe [along mm, across mm, resistance mm, in].
- Error no_route → home() and call again.
- Error strip_not_measured or charger_not_measured → look at the wrist images (obs): bring that arm's camera right above the strip or the lying charger, about 15 cm up, the gripper tipped forward so the camera looks straight down, and call again.
- Error missed (the tool already looked again once) → open the gripper, lift, locate the charger again and call again.
- Error refused → result["phase"] says where it stopped: look at the images and finish that part by hand in the same way.
- Error not_inserted → the charger is still held just above the slots. With steps to spare beyond the ones for letting go and going home, try more places by hand the same way (lift, shift about a millimetre, press a little below the strip's top, compare the wrist images before and after); else home().
Watch for:
- Error not_seated (let go and home, but the episode did not end) → look at the head image: a charger lying on the table or on the strip has fallen out; there are rarely enough steps left to start again.

### S3 Finish
- plug_charger ends with both grippers open and home(); nothing else is needed when the episode ends.

## Done checklist

All items are needed for the full score.

- C1 The charger's prongs are fully inside one pair of slots, its body down on the strip's top.
- C2 The charger stands straight upright on the strip by itself, port end up.
- C3 Both arms are back at the start pose.
