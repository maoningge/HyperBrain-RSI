# fold_clothes_random scoring (optimizer only)

Source: RoboDojo `task/RoboDojo/tasks/fold_clothes_random.py`, `task/RoboDojo/config/fold_clothes_random.yml` (both diffed against the `fold_clothes` files), `env/reward_manager/reward_manager.py`, `func_parser.py`, `src/eval_client/eval_env.py`, `env/scene_manager/objects/garment.py`, `env/environment/base_env.py`, `utils/transformer.py` and the asset metadata `Assets/Object/RoboDojo/Garment/Top_Long/*/metadata.json` at hpp 42af95e (scoring code as official 09bd5f5), read 2026-10-29.

## Scene

- One long-sleeve top (`Garment/Top_Long`, asset 6, 7 or 11; bounding box 0.50–0.56 × 0.29–0.33 m) lies flat in front of the robot, placed at x -0.02…0.02, y -0.25…-0.18, yaw up to ±25° (`fold_clothes_random.yml:4-6`).
- Clutter objects (`nums: 20`, one per category) are scattered over the table (x -0.6…0.6, y -0.5…0.5), keeping clear only the strip x -0.35…0.35, y -0.5…-0.4 (`fold_clothes_random.yml:19-34`). No check names them.
- The checks use named single mesh vertices from the metadata: `left_sleeve`, `right_sleeve`, `left_chest`, `right_chest`, `left_hem`, `right_hem`, `left_shoulder`, `right_shoulder`.
- "Garment x/y": the offset between two points is projected onto the garment's own x and y axes, not onto the world axes. The axes come from the garment prim's world pose (`func_parser.py:1234-1355`; `garment.py:271-289`), which the code sets only at creation and reset (`garment.py:178, 261-269`; `eval_env.py:248`). They stay at the start yaw while the cloth moves. This is the CPU path, the code default (`base_env.py:15`); on the GPU path the orientation is None and these checks could not run.

## Definitions

- "Left sleeve in": `left_sleeve` − `right_chest` has a garment-x offset in (−0.125, 0.14) and a garment-y offset in (−0.125, 0.14). "Right sleeve in": `right_sleeve` − `left_chest`, x in (−0.14, 0.125), y in (−0.125, 0.14). Each sleeve goes to the chest point on the opposite side.
- "Body folded": on each side, hem − same-side shoulder has a garment-x offset in (−0.12, 0.12) and a garment-y offset in (−0.095, 0.17); and the hem line (`left_hem`→`right_hem`) and the shoulder line (`left_shoulder`→`right_shoulder`), projected on the table plane, are less than 45° apart. The lines are directed (plain 0–180° angle, `utils/transformer.py:21-25`): both must run the same way. (`fold_clothes_random.py:26-52, 82-103`; `func_parser.py:2414-2471`)
- "Release moment": the step at which both grippers become ≥ 0.7 open after at least one was below 0.7 (rising edge).

## Levels

Scoring identical to fold_clothes; the files differ only in the class name (`fold_clothes_random.py:197`), the garment assets (6, 7, 11 instead of 1, 4, 9; `fold_clothes_random.yml:13`) and the clutter.

| Level | Task card | Scoring code checks |
|---|---|---|
| 20 | When the gripper opens, both sleeves are folded inward close to the opposite chest points. | At a release moment only: both sleeves in |
| 100 | Both sleeves are folded inward, the hems are close to the shoulder points in x/y, the hem line is aligned with the shoulder line within the angle threshold, and the robot returns to origin. | At a release moment only: both sleeves in and body folded. Does not check the return to origin |
| Success (card's 100) | | Only at the step where "both grippers ≥ 0.7 open and both arms back at the start pose (handbook J1)" becomes true (rising edge): both sleeves in and body folded (`fold_clothes_random.py:105-109`) |

- Levels are checked only at release moments, each independently (`by_count`); a level once passed is kept (`fold_clothes_random.py:181-190`; `reward_manager.py:298-313, 336-355`).
- Score gate: a reached 100 level counts only with success; without success the episode scores 20 (`reward_manager.py:619-632`). Success ends the episode and scores 100 (`eval_env.py:799-806`).

Done checklist: C1 is "both sleeves in" (each sleeve point within the garment-x/y box around the opposite chest point), needed at the release after the second sleeve for the 20 and again at the hem release and at success; C2 the hem − same-side shoulder offset part of "body folded"; C3 its 45° directed hem-line vs shoulder-line angle check; C4 the release-moment gripper check (both ≥ 0.7 open) of the level rows and success; C5 the arm check of the success row (handbook J1).

## Failure that cannot be undone

- One query per arm, checked at the step when that arm arrives back at its start pose (rising edge of J1 for that arm; grippers do not matter): if at that moment the body is folded and either sleeve is out (garment x or y), the episode fails at once (`fold_clothes_random.py:110-121`; `reward_manager.py:449-494, 294-296`). A 20 already earned is kept (the failure does not reset scores, `reward_manager.py:589-632`), but nothing more can be gained.
- So: both sleeves in before the body fold, and still in after it. Bringing an arm back to its start pose with the body folded and a sleeve out ends the episode.

## Traps

- Pushing or dragging cloth with open grippers never triggers a check: levels are checked only when a gripper opens. The 20 is earned at the release after the second sleeve, if the first sleeve is still in.
- Success is checked only at the step its condition becomes true. If the fold is not complete then, it is checked again only after the condition breaks and returns (an arm leaves its start pose and comes back, or a gripper closes and reopens).
- The success check includes the sleeves: after the body fold, the sleeve points (now inside the fold) must still be in range of the opposite chest points.

## Episode

- Step limit 500: counted in executed actions; one action is one env step of 40 ms simulated time (25 Hz), so the episode has 20 s of simulated time. Thinking time is free: the simulator only advances when an action is executed. (`fold_clothes_random.py:9`; `src/eval_client/eval_env.py:368-371`)
- The episode ends at success, and at once when a query fires. (`reward_manager.py:527-587`; `eval_env.py:841-861`)

## Not traced

- The rest positions of the named points (the garment meshes are not in the local copy), so how far each sleeve must travel and which world side is the garment's `left`.
