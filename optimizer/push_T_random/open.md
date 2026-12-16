# push_T: to verify in simulation (optimizer only)

Sources: `demo_stats.json` (all 100 demos, teleoperation) and `views/` (10 demos: 2623, 2691, 2619 by strata, 2608, 2611, 2607, 2648, 2613, 2601, 2694 by random fill, seed 0; questionnaire answered by Claude Opus 5.5 subagents, one per demo, 2026-10-26). `views/pilot/2691.json` was the trial of the first questionnaire and is not counted.

- How tight "aligned" is: viewers saw thin slivers of the pad in 6/10 final views although every demo is a recorded success; the scoring code allows 0.007 m and 7°. Judging alignment by eye from the cameras will not be enough; it needs measured poses of the T and the pad.
- How our fist push turns the T: which contact points and directions turn it which way, and by how much.
- Which arm to push with: no rule is visible in the 10 viewed demos (left only 33, right only 25, both 42 over all 100).
- When `pre_state` is taken for the lift check (see scoring.md); pushing the T against the pad edge could raise it.
- `push_T_random.py` not read: whether the random version changes the T, the pad, or the table.
