# fill_egg_holder

## Task card

Instruction: Place the four eggs from the basket into the egg holder, then close the lid.

Description: There is a woven basket containing four eggs and an egg holder. The robot needs to pick up the eggs one by one, place all four into the egg holder, and then close the lid.

Demo data source: Teleop

| Score | Condition |
|---|---|
| 0 | No egg is placed into the egg holder. |
| 10 | Any one egg is inside the egg holder and close to the holder bottom, with the gripper open. |
| 25 | Any two eggs are placed correctly into the egg holder. |
| 40 | Any three eggs are placed correctly into the egg holder. |
| 90 | All four eggs are placed in the holder, but the lid is not fully closed yet. |
| 100 | All four eggs are in the holder, the holder lid is correctly and fully closed, and the robot returns to origin. |

## Throughout

- Use only the arm on the basket's side of the table; the other arm stays at its start pose the whole episode.
- The egg holder has four cups in two rows; its lid stands open at the holder's far edge (away from the robot), hinged along that edge.
- An egg only counts when it sits down in its cup, end first. An egg lying across a cup's rim does not count.
- The fourth egg is worth 50 points and the closed lid only 10: put all four eggs in before the lid, and close the lid only when the steps allow.
- The task tools do the work: survey measures everything once, place_egg puts one egg into one cup in one call (it grips the egg from above by its two ends, carries it to over the cup, tips the hand so the egg's lower end hangs over the hole and lets go just above it), close_lid closes the lid. They plan each move with robo's planner before anything moves and move empty-handed at speed 2 and holding at 1.5; for this task that overrides the robo reference's advice to carry slowly.
- Import them with: from tools.fill_egg_holder.survey import survey; from tools.fill_egg_holder.place_egg import place_egg; from tools.fill_egg_holder.close_lid import close_lid.
- Do not write grasps or carries yourself, and do not use look_at: the parked arm already gives the basket, the eggs and the holder a second view. When a tool fails, call survey(robo) again and the same tool with the new result.
- A smooth run takes about 450-500 of the 700 steps. place_egg starts no egg it cannot finish while robo.home() still fits.

## Subgoals

### S1 Look once
Done when: you hold survey's result with the basket, the eggs, the holder's four cups and the lid.
How:
- s = survey(robo): the basket-side hand goes to its look pose and everything is measured. Look at the images (robo.obs()).
- s["result"]["missing"] lists what was not measured. Eggs missing: call survey(robo) again once; still missing, go on with the eggs measured (place_egg measures each egg again before gripping it).

### S2 Put the four eggs into the cups
Done when: each of the four cups holds one egg sitting down in it, and the gripper is open.
How:
- In one program, one call per cup, in the order of s["result"]["cups"] (far row first, the cup away from the basket first): r = place_egg(robo, s, name) for name, _, _ in s["result"]["cups"]. Check r["ok"] after each and stop the program at the first failure.
Watch for:
- missed or no_plan → call place_egg again for the same cup (it measures the eggs afresh itself). A later survey(robo) often misses the cups once eggs sit in them: keep using the first survey's result for place_egg and close_lid.
- dropped (the egg slipped out of the fingers on the way) → robo.obs() and look where it lies, then call place_egg again for the same cup.
- no_budget → go to S3 if the four eggs are in, else open the gripper and robo.home().
- r["result"]["rim"] True (the egg may sit on the rim) → look at the wrist image; an egg lying across the cup: survey(robo) again and place it again after the other cups.

### S3 Close the lid
Done when: the lid lies flat over all four cups and every egg is still in its cup.
How:
- Right after the fourth egg: close_lid(robo, s). It draws the lid toward you from behind until it falls shut, and measures it.
Watch for:
- closed False → close_lid(robo, s) once more if the steps allow.

### S4 Finish
- robo.gripper(arm, 1) to open the gripper fully, then robo.home().

## Done checklist

All items are needed for the full score.

- C1 Each of the four eggs sits down in its own cup of the egg holder, none on a rim or on another egg.
- C2 The egg holder's lid is fully closed over the four eggs.
- C3 Both grippers are open.
- C4 Both arms are back at the start pose.
