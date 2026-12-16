# pour_balls_into_vase: to verify in simulation (optimizer only)

Sources: `demo_stats.json` (all 100 demos, teleoperation) and `views/` (10 demos: 2323, 2313, 2307, 2354 by strata, 2308, 2311, 2348, 2301, 2391, 2394 by random fill, seed 0; questionnaire answered by Claude Opus 5.5 subagents, one per demo, 2026-10-26). `views/pilot/2323.json` was the trial of the first questionnaire and is not counted.

- Passing the cup: whether our two arms can hand the cup over reliably, or whether a single arm reaching across works better for us. The teleoperator passed it in 7/10 viewed demos.
- The pour itself falls between the one-second keyframes: no frame shows the balls leaving the cup, so how far to tip and for how long is unknown.
- Whether all seven balls land inside the vase's bounding box, which is what the scoring code checks.
- How high above the vase opening the cup was held: the head camera looks straight down and cannot show height.
- 2307: one short close and reopen on the cup's bottom before the real grasp (a missed grasp).
