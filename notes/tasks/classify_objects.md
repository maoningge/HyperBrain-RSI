# classify_objects

## Task card

Instruction: Sort the objects by category into the three baskets.

Description: There are three categories of objects and three baskets. The robot needs to group the objects by category and place each category into a separate basket. Any basket can be used for any category, as long as objects of the same category are placed together.

Demo data source: Teleop

| Score | Condition |
|---|---|
| 0 | No category basket is completed. |
| 15 | One basket contains exactly one complete object category, with no objects from other categories, and the gripper is open. |
| 40 | Two baskets each contain exactly one complete category. |
| 100 | All three categories are separated into three baskets, the objects are settled inside the baskets, and the robot returns to origin. |

## Throughout

- The objects are of three kinds, drawn from watches (a band with a round or square face, fitness bands too), action cameras (small boxes with a lens), pens (thick or slim), toy cars (cars, trucks, diggers, wooden or metal) and figurines (small dolls).
- Objects of one kind can differ in color, size and shape; sort by kind, not by look.
- The three baskets stand in a row on the far side of the table: left, middle, right. Any basket can take any kind; a basket counts only once it holds its whole kind and nothing else.
- Steps are the limit here. Move every object with sort_object (about 55-80 steps each); do not write moves of your own except to recover from a failed call.
- Task tools: `from tools.classify_objects.park import park`; `from tools.classify_objects.plan_baskets import plan_baskets`; `from tools.classify_objects.sort_object import sort_object`.
- Move one arm at a time; the other arm waits at the look pose (park()), out of the head camera's view and out of the moving arm's way.
- Keep the speeds the tools choose (empty hand at 2, holding at 1.5; above 1 only task tools may ask for it); do not slow carries down.
- Do not call home() before the last object is in, and do not call look_at: parked, the two wrist cameras already see the table, so locate measures the objects in two views for free.
- Run the jobs in one run_python loop and check each call's result there; before each job, stop starting new objects when steps_left is less than the largest steps a sort_object call has used so far plus 45 (the final home()).
- Pass long=True for pens and toy cars: sort_object turns them to lie along the basket's length, near its middle. A pen lying across a basket stood up against its wall above the rim, and a toy car tipped in the fingers when the hand tilted over the basket.

## Subgoals

### S1 Look at everything
Done when: every object on the table has a kind, a locate result and words that find it, and the three baskets are located.
How:
- park() (both arms), then robo.obs(): the head image shows the whole table, each wrist image one half of it.
- In the head image, name each object and its kind; check the wrist images for small objects.
- Locate each object with its own words and hint=[u, v] on it in the head image; quality.height_source should be "measured". If it says needs_second_view, pass height= from a measured object of the same look, or locate again with other words.
- Locate the three baskets (by their colours, e.g. "white basket") and tell them apart by x: left, middle, right.

### S2 Plan
Done when: each kind has a basket and the jobs are in order.
How:
- plan_baskets(robo, objects, baskets) with objects = [{"kind": ..., "obj": locate result, "text": words, "hint": [u, v]}, ...] and baskets = {"left": ..., "middle": ..., "right": ...}.
- It gives each kind the basket that needs the fewest hand-overs (the left basket is filled by the left arm, the right basket by the right arm, the middle one by either) and lists the jobs one arm at a time.
- An object in its result's unreachable list: locate it again (it may be mislocated); if it really lies out of both arms' reach, leave it.

### S3 Fill the baskets
Done when: every job is done or the steps are too few for another object.
How:
- For each job: when job["arm"] differs from the previous job's arm, park(robo, previous arm) first.
- sort_object(robo, job["arm"], obj, to, k=job["k"], long=..., text=words, hint=hint, others=[locate results of the objects still on the table]): to is baskets[job["to"]], or job["spot"] for a hand-over (job["to"] == "spot").
- After a hand-over, keep result["set_down"] as that object's obj (and drop its hint: the tool finds it at the spot); its job with "after" moves it from there.
- Count k yourself if you change the order: how many objects that arm already put into that basket.
Watch for:
- missed (fingers closed on nothing) → locate the object again (it may have moved) and call once more.
- dropped (fell in the carry) → locate it where it lies and sort it again; one in the wrong basket must come out (another kind in a basket voids that basket).
- no_plan for this arm → park it and let the other arm set the object down on a hand-over spot (to=[x, y], a free table point in front of the middle basket), then take it from there.
- An object knocked by a grasp → locate it again before its own job.

### S4 Check
Done when: each basket holds one whole kind, nothing else, nothing rests on a rim or high on top of other objects, and no object is left on the table.
How:
- robo.obs() (free) and look at the head image and the wrist images.
- Fix what is wrong with sort_object while the steps allow: an object of another kind out of a basket into its own, an object on a rim or the table into its basket.

### S5 Finish
- robo.home(): both grippers open, both arms back to the start pose; the episode ends at once when every kind is in its own basket.

## Done checklist

All items are needed for the full score.

- C1 All objects of each kind lie inside one basket, and each kind has its own basket.
- C2 No basket holds an object of another kind.
- C3 Every object rests inside its basket below the rim, none lying high on top of other objects.
- C4 Both grippers are open.
- C5 Both arms are back at the start pose.
