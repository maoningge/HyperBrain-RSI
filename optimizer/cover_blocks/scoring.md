# cover_blocks scoring (optimizer only)

Source: RoboDojo `task/RoboDojo/tasks/cover_blocks.py`, `task/RoboDojo/config/cover_blocks.yml`, `env/reward_manager/reward_manager.py`, `func_parser.py`, `src/eval_client/eval_env.py`, `env/scene_manager/layout_manager.py`, `utils/transformer.py` and `Assets/Object/RoboDojo/Rigid/{cup/00001,cube/0000{4,5,6}}/metadata.json` at hpp 42af95e (scoring code as official 09bd5f5), read 2026-10-29.

## Scene

- Blocks `red`, `green`, `blue` (0.025 m cubes) at y −0.13, on x −0.2, 0 and 0.2 in random order (each block's config `xlim` lists the three points).
- Cups `cup0`–`cup2` (0.072 m wide and tall) start upside down at y −0.23 (nearer the robot), x −0.2, 0, 0.2: one in front of each block, none covering.
- "Left / middle / right block" = the blocks sorted by their start x (smaller x = robot's left), fixed once at episode start (`cover_blocks.py:19-34`; `eval_env.py:771-774`).

## Levels

- "Covered": some cup (any of the three) has its bbox footprint containing the block's footprint, the block's top below the cup's top, and the cup's lowest point (its rim, upside down) less than 0.03 m above the block's bottom (`func_parser.py:822-890`). Boxes are the metadata `oriented_bbox` corners in world frame (`layout_manager.py:454-475`; `utils/transformer.py:81-101`): the block's is its 0.025 m cube; the cup's footprint is a 0.072 m square turned about 7° from the cup's axes, so with the cup at its start yaw its center must be within about 0.022 m of the block center along x or y. Lifting a cup straight up uncovers its block once the rim is 0.03 m or more above the table.
- "Cups upside down": each cup's local −z within 10° of world up. Every stage checks all three cups.

| Level | Task card | Scoring code checks |
|---|---|---|
| 0 (not on the card) | | Stage 1: left block covered, middle and right not. Stage 2: left and middle covered, right not. Both score 0 but must be passed, in this order, before level 5 |
| 5 | All three blocks are covered by cups from left to right. | Stage 3: all three covered |
| 15 | After all blocks are covered, the red block is uncovered first while the green and blue blocks remain covered. | Stage 4: red not covered; green and blue covered |
| 30 | The red and green blocks are uncovered in order while the blue block remains covered. | Stage 5: red and green not covered; blue covered |
| 100 | All three blocks are first covered from left to right, then uncovered in red, green, and blue order; cup orientation remains valid and the robot returns to origin. | Stage 6: no block covered. Does not check the return to origin |
| Success (not on the card) | | The same six stages as a sequential check list, passed in order, one per step at most; the sixth also needs both arms back to origin (J1) (`cover_blocks.py:36-92`) |

All stages also need the three cups upside down. No gripper check anywhere.

- Levels use transition mode: checked in order, at most one level gained per step, and a level once reached is kept (`reward_manager.py:323-334`).
- Score gate (`reward_manager.py:619-632`): a reached 100 level counts only with success; without success the episode scores 30.
- Success ends the episode at once and scores 100 whatever the levels (`eval_env.py:799-803`).

Done checklist: C1 is stages 1–3 (level 5), C2 stage 4 (level 15), C3 stages 5–6 (levels 30 and 100), C4 stage 6's no-block-covered check and the three 0.05 m block-displacement count checks, C5 the cups-upside-down check of every stage, C6 the arm check of the success list's sixth stage. C1–C3 depend on memory of the episode, not only on the final images.

## Failure that cannot be undone

- A block more than 0.05 m (3D) from its start position at any step marks the episode failed at once (three count checks with target 0, `cover_blocks.py:93-95`; `func_parser.py:75-99`; start pose taken at reset, `eval_env.py:243`). Levels reached before are kept (`reward_manager.py:391-405, 579-583`; `eval_env.py:804-805`).

## Traps

- The order is by block position, not by cup: any cup may cover any block, and which cup is lifted is not checked.
- Stage 1 needs the left block covered while middle and right are still uncovered; covering another block first stalls everything until it is uncovered again. Likewise stage 4 needs red uncovered while green and blue are still covered.
- Cup orientation is checked only as part of each stage: tilting a cup while carrying it costs nothing, but a cup left on its side or upright blocks every later stage.
- The final stage needs all three cups set down upside down away from the blocks (or with rims 0.03 m or more above them).
- "Remember their colors" is not checked; only the block positions and coverage are.

## Episode

- Step limit 800: counted in executed actions; one action is one env step of 40 ms simulated time (25 Hz), so the episode has 32 s of simulated time. Thinking time is free: the simulator only advances when an action is executed. (`cover_blocks.py:9`; `src/eval_client/eval_env.py:368-371`)
- The episode ends at the first step where the success check holds, and at once when a count check is exceeded. (`reward_manager.py:294-296, 361-389`; `eval_env.py:841-861`)
