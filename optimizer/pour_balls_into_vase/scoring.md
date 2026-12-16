# pour_balls_into_vase scoring (optimizer only)

Source: RoboDojo `task/RoboDojo/tasks/pour_balls_into_vase.py`, `env/reward_manager/reward_manager.py` and `func_parser.py` at commit 09bd5f5 (2026-10-12), read 2026-10-26.

## Levels

No partial scores: the task scores 100 only on success.

| Level | Task card | Scoring code checks |
|---|---|---|
| 100 / success | All seven balls are inside the vase, the cup is upright, and the robot returns to origin. | All in one step: each of sphere_0 … sphere_6 inside the vase's bounding box (`is_A_in_B`); the cup's z axis within 15° of vertical; both arms back to origin (end effector within 0.15 m of its start position on every axis and within 20° of its start orientation). Grippers are not checked |

## Episode

- Step limit 600: counted in executed actions; one action is one env step of 40 ms simulated time (25 Hz), so the episode has 24 s of simulated time. Thinking time is free: the simulator only advances when an action is executed. (`src/eval_client/eval_env.py:368-371`)
- The episode ends at the first step where the success check holds, and at once when a count check is exceeded. (`reward_manager.py:294-296, 376-389`; `eval_env.py:841-861`)

## Not traced

- How `is_A_in_B` tests containment against the vase bounding box (code read only up to fetching the box).
