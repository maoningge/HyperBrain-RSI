# put_bottles_into_dustbin: to verify in simulation (optimizer only)

Sources: `demo_stats.json` (all 100 demos, teleoperation) and `views/` (10 demos: 2723, 2748, 2776 by strata, 2708, 2711, 2707, 2713, 2701, 2791, 2794 by random fill, seed 0; questionnaire answered by Claude Opus 5.5 subagents, one per demo, 2026-10-26). `views/pilot/2723.json` was the trial of the first questionnaire and is not counted.

- Which bottles our left arm can reach directly: the teleoperator passed 19/23 right-side bottles but reached 4/23 directly. The reach limit of our arm sets where passes start.
- Passing a bottle between our grippers: where and how high the teleoperator did it is not visible from the top-down head camera.
- Whether a dropped bottle always lands inside: the inside of the dustbin is dark, and 16/40 drops could not be confirmed from the keyframes.
- Whether the dustbin is always on the left: all 10 viewed demos had it there; the card speaks of a "shifted table layout".
