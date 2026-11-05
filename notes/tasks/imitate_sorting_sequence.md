# imitate_sorting_sequence

## Task card

Instruction: Observe the object placement order, remember it, then place the corresponding objects into the basket in the same order.

Description: There are five categories of objects, with five objects on each side. The opposite robot places its objects into the basket on the right side in a certain order. The robot needs to observe and remember this sequence, then place its corresponding objects into the basket in the same order. This is a memory-based imitation task.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | The first sequence step is not completed, or the policy robot moves before the opposite robot arm finishes. |
| 5 | The first target object is placed into the policy basket, later target objects are still outside it, all demonstration objects remain in the demo basket, and the gripper is open. |
| 15 | The first two target objects are placed in the correct sequence. |
| 30 | The first three target objects are placed in the correct sequence. |
| 50 | The first four target objects are placed in the correct sequence. |
| 100 | All five target objects are placed in sequence, all demonstration objects remain in the demo basket, the gripper is open, and the robot returns to origin. |

## Throughout

- Across the table the opposite arm first puts its five objects into the far basket on the right, one at a time; each of your five objects is the twin (same model, same look) of one of its objects.
- The five kinds are a toy car, an action camera, a mobile phone, a watch and a small doll; their looks change between layouts, so pair each of yours with its far twin by look.
- Your basket is the white basket at the front left, beside the left arm.
- Do not move either arm until the opposite arm has put all five objects in and stands still back at its start pose; any earlier move scores zero.
- The opposite arm moves only while you execute steps: advance it with robo.wait(). obs() and locate() are free and move nothing; look_at() moves an arm.
- Your objects go into your basket in exactly the order their twins went into the far basket, one at a time, each only after all earlier ones are in; an object let go inside it out of turn cannot be undone.
- The placing is one call: sort_into_basket (`from tools.imitate_sorting_sequence.sort_into_basket import sort_into_basket`) with your five objects' locate results in the recorded order and your basket's. It puts them in one at a time with the left arm; an object the left arm cannot reach is first brought by the right arm to a free spot near the middle of the table, while the left arm works on the earlier ones. Do not place objects by hand unless it stops.
- Never touch the far basket or the objects in it.
- Steps are tight: the opposite arm takes about 400–580 steps and sort_into_basket about 650–1050 more; once the opposite arm has finished, do not spend steps on waiting, looking with look_at or extra moves.

## Subgoals

### S1 Watch the opposite arm and record the order
Done when: the opposite arm stands still at its start pose, all five far objects are in the far basket, and you hold the order as a list of your five objects.
How:
- Before any step, call obs(), name the five far objects and your five, pair each of yours with its twin, and keep this start image.
- While the opposite arm works, locate() your five objects and your basket (free) and keep the results; sort_into_basket uses them as they are.
- Then repeat robo.wait(40) followed by obs(): each time, note which far object has left the far table since the last look (it is now in the opposite gripper or in the far basket) and append its twin to the order.
- Each of its pick-and-place cycles takes roughly 80–100 steps, so a look every 40 steps sees every one; two looks per turn (wait, obs, wait, obs) halve the turns.
- Once its fifth object is in the far basket, wait in short steps (wait(10)) until it stands still: every step it stands still before you notice is lost.
- The head image shows the far table; at the start pose the two wrist cameras also look across the table at the far objects and the far basket.
- It has finished when the far table is empty and the arm stands upright at the far edge again, as in the start image.
Watch for:
- A far object hidden behind the opposite arm → wait a few more steps and look again before deciding which one it took.
- locate() asks for a second view while the opposite arm is still working → locate it again with height= the height of a similar object you measured; only if that fails, look_at() and locate again after the opposite arm has finished.
- Opposite arm still moving after the last object went in → keep waiting in short intervals until it stands still.

### S2 Put the five objects into your basket in the recorded order
Done when: all five of your objects lie inside your basket, put in one at a time in the recorded order, and both grippers are open.
How:
- sort_into_basket(robo, [your objects' locate results in the recorded order], your basket's locate result): it measures each object again from straight above before gripping it, with the words its locate result carries (pass names=[...] in the same order only to use other words).
- When it returns ok, obs() and check that all five lie inside the basket.
Watch for:
- ok False → result next is the index of the first object still outside the basket and error says why: not_holding (it already tried twice: locate that object again, replace its entry in the list and call again with start = next); dropped (the object fell on the way to the basket: put it into the basket by hand, then call again with start = next + 1); move_failed or unreachable (status() and obs(): put the object the message names into the basket by hand, left arm, gripping from above with rpy [0, 0, grasp_yaw]; then call again with start = the index after it).
- An object on the rim or outside the basket after the call → pick it up with the left arm and put it inside before anything else.

### S3 Finish
- home(): both arms back to the start pose (it opens the grippers).

## Done checklist

All items are needed for the full score.

- C1 All five of your objects lie inside your basket at the front left, none on its rim.
- C2 Your record shows they went into your basket one at a time in the order their twins went into the far basket.
- C3 All five far objects are still inside the far basket.
- C4 Both grippers are open.
- C5 Both arms are back at the start pose.
