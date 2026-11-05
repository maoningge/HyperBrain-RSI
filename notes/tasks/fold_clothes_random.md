# fold_clothes_random

## Task card

Instruction: Fold the clothes neatly.

Description: There is a piece of clothing. The robot needs to fold it neatly.

Demo data source: DateGen / Random eval-only

| Score | Condition |
|---|---|
| 0 | The sleeve-fold condition is not reached. |
| 20 | When the gripper opens, both sleeves are folded inward close to the opposite chest points. |
| 100 | Both sleeves are folded inward, the hems are close to the shoulder points in x/y, the hem line is aligned with the shoulder line within the angle threshold, and the robot returns to origin. |

## Throughout

- The garment is a long-sleeve top lying flat, collar away from the robot, hem toward it, sleeves spread out to the sides; its color, pattern and turn change between layouts.
- Order: the left hand folds the left sleeve across the body, then the right hand folds the right sleeve across, then both hands together fold the hem up onto the shoulders, then home().
- Each sleeve crosses to the chest on the other side; each hem corner goes to the shoulder on its own side.
- Fold only with the tools: `fold_sleeve(robo, arm, cuff, garment, then=None)` (`from tools.fold_clothes_random.fold_sleeve import fold_sleeve`) and `fold_hem(robo, garment, now=None)` (`from tools.fold_clothes_random.fold_hem import fold_hem`). They grip, carry and let go (a sleeve laid down low, the hem flipped over in the air), with robo's planner checking every move first.
- Each sleeve is folded once: after fold_sleeve returns ok it lies in place. Do not measure a cuff again or fold a sleeve again: a folded cuff is hard to make out in the image, and a fold from a wrong point undoes a good one.
- fold_hem tells whether the hem held: measure the hem corners where they lie now and call it again with now=. When both are in place nothing moves (in_place True, no steps); otherwise it folds again only a corner that did not fold over at all.
- garment: four points measured once at the start with point_at in the head image, robot's left and right: {"left_shoulder", "right_shoulder", "left_hem", "right_hem"}, each [x, y]. A shoulder is where the top edge of the body meets the sleeve, on the collar side; a hem corner is where the hem edge meets the side of the body. Point on the cloth a little in from its edge. Keep passing the same garment to every call.
- When other objects share the table, fold only the garment and leave the rest where it is; when one lies on the garment, move it off to a clear spot first.
- The tools do not see other objects: before a fold, check in the head image that nothing stands where the cuff or the hem will be carried, or where a hand goes down; when something does, move it off to a clear spot first.
- Steps run out first: a sleeve costs about 75-120 steps, the hem about 65-80 (115-135 when the corners lie close together and the hands go one after the other), home() about 40; a whole fold about 300-390. A fold done again costs about 60-100. The tools do not start a fold when the steps left would not cover it and home() after it (error steps): then home() at once.
- home() only after the hem fold and its check, never to get an arm out of the way (the tools move a hand aside themselves when it blocks the other). With the hem folded and a sleeve not in place, home() scores nothing more.

## Subgoals

### S1 Measure the garment
Done when: the four garment points and both cuffs are known.
How:
- obs(), then point_at in the head image on each shoulder, each hem corner and each cuff (the very end of the sleeve). Keep them: the shoulders and cuffs are measured once, the hem corners once more after the sleeves (S3).
- Check them before folding: the hem corners lie nearer the robot than the shoulders, and "left" is the point on the robot's left.
- When the cloth's colour is close to the table's, or the light tints both alike, first make out the whole outline of the garment in the head image, then point about 1-2 cm inside its edge.
- The garment may lie turned: left and right are its ends nearer the robot's left and right hands; its collar is the end farther from the hem corners, and the tools take its turn from the hem corners.

### S2 Fold both sleeves across the chest
Done when: both fold_sleeve calls returned ok.
How:
- `fold_sleeve(robo, "left", cuff_left, garment, then=cuff_right)`: it lays the left cuff on the right upper chest, past the middle line, and moves the right hand above the right cuff on the way.
- `fold_sleeve(robo, "right", cuff_right, garment)`.
- Then go straight on to S3: no check of the sleeves.
Watch for:
- error unreachable or a move error before the cuff was gripped → measure that cuff again where it lies and call again.

### S3 Fold the hem up onto the shoulders
Done when: both hem corners lie at the shoulders (fold_hem says in_place True), the sleeves covered beneath, both grippers open.
How:
- First obs() and point_at both hem corners again where they lie now, and put them into the garment: `garment = {**garment, "left_hem": [x, y], "right_hem": [x, y]}`. Folding the sleeves draws the hem in (about 3 cm at each corner on a wide garment), and a hand sent to the old corner closes beside the cloth. Keep the shoulders measured at the start: the folded sleeves hide them.
- With about 200 steps or more left: `fold_hem(robo, garment)`: both hands grip the hem near its corners, pull it back a little, swing it up and forward and let go in the air a little past the middle of the body: it falls over onto the shoulders. Then they rise a little.
- Then point_at both hem corners where they lie now and call `fold_hem(robo, garment, now={"left": [x, y], "right": [x, y]})`: in_place True → nothing moved; a corner that did not fold over at all is folded again from where it lies; a corner folded over but not at its shoulder is left as it is (part_up).
- Always make this check before home(). When it folded a corner again (folded not empty), check again the same way, as long as about 130 steps or more are left (a fold about 80, home() about 40); then go on to S4.
Watch for:
- part_up → leave it: gripping a folded corner from above drags the layers beneath along and bunches the cloth.
- The cloth has bunched into a lump → do not keep gripping at it: go on to S4.

### S4 Home
- home() after S3 (or at once when a tool says error steps). When the episode ends there, the fold scored in full. When it does not end and about 130 steps or more are left, the hem is not in place: obs(), point_at both hem corners where they lie now, `fold_hem(robo, garment, now=...)`, then home() again; repeat while the steps allow. Otherwise robo.done(). Never fold a sleeve again after home().

## Done checklist

All items are needed for the full score.

- C1 Both sleeves are folded across the body, each toward the chest on the other side, and no sleeve end shows outside the folded garment.
- C2 The hem is folded up onto the body, each hem corner at the shoulder on its own side.
- C3 The folded hem edge runs parallel to the shoulder line, the hem's left corner on the left shoulder and its right corner on the right shoulder.
- C4 Both grippers are open.
- C5 Both arms are back at the start pose.
