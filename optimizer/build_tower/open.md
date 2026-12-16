# build_tower: to verify in simulation (optimizer only)

Sources: `demo_stats.json` (all 100 demos, episodes 100–199, scripted generation) and `views/` (10 demos: 123 by strata, 108, 111, 107, 148, 113, 101, 191, 194, 154 by random fill, seed 0; questionnaire answered by Claude Opus 5.5 subagents, one per demo, 2026-10-27). `views/pilot/123.json` was the trial of the first questionnaire and is not counted.

- Board lift: the demos move both boards with both arms at once (two simultaneous holds per episode, 100/100). Whether our primitives can lift and set a board level with two arms in sync, or whether one arm gripping the board's middle works as well, is unknown.
- Support grouping (#71): our executor has to remember which side each support started on, since the four look identical. Check in runs that the lower layer used one support from each side; a score stuck at 10 with a complete-looking lower layer points to this.
- Rolled supports: a support rolled onto a side face looks upright but fails the 5° check. Check in runs (truth.npz) how often a support or board ends up on another face after a placement.
- Placement precision: the plank and the roof have the tightest centering tolerance and the plank also a heading tolerance. Measure in runs the offset our locate/align primitives leave at release, per layer.
- Plank turn: the plank starts across the boards and must be turned before placing; check that the wrist yaw our primitives can reach covers that turn from both sides of the table.
- Step budget: the demos use about 70% of the step limit. Measure how many steps our pick-and-place takes per piece; ten holds may not fit.
- Return to origin: without it a complete tower scores 30. Check that the retreat path does not touch the tower.
- Demo strata: `first_arm`, `arms_used`, `n_holds_bin` and `simultaneous_hold` take one value each over all 100 demos, so the stratified pick is one episode and the rest is random fill. The only robot-side variation is the arm of the last two holds (plank and roof side: RL 36, LR 35, LL 16, RR 13); the random fill covered all four.
- Official agent rollouts (HF `Solomonz/roboprobe-astra-rollouts`, GPT-6-Astra 16.4 points, 2% success on build_tower) were not read; they would show where an agent fails on this task.
- Upper-support spacing: all 20 viewed upper supports sat about a quarter of the lower board's length in from its ends, under the middle board's ends. Whether our placement needs that spacing or only needs the supports inside the middle board's span is untested.
- Upper-support centering across the lower board's width: 2/20 could not be judged from the head view (it looks down at an angle and cannot show near-far offsets well). Our executor needs a wrist view for this check.
- The middle board ended visibly off the lower board's center in 1/10 viewed demos (194) and slightly in another (111); the scoring tolerance there is the loosest of the three centering checks, so this is not expected to matter.
- Which support went low: the inner support of each side went to the lower layer in 9/10 viewed demos (ids S2 and S3); this is probably the generator's choice and is not in the notes.
- Release contact for supports was hidden by the gripper in the head view in 4/40 holds; the wrist views showed no drop in the rest.
## Round 1 findings (training seed 0, 4/10 success, mean 52)

- Board lift (answered): both arms in sync worked for both boards; the lower layer reached 10 in 10/10. Single-arm centre grip of the middle board also reached 30 (2 episodes).
- Main loss: crossings over the tower. In 5/10 a move changed height while crossing the tower or crossed it too low: open fingers sinking diagonally from above the upper supports toward the middle board (2), middle board carried rising into the upper supports (1), plank carried rising into the middle board (1), roof carried level at the reach ceiling into the plank (1). The event step in the digest's World events is the step_before of the offending call. The 4 successes carried the middle board up, level, down. Geometry: with yaw 90 the trailing open finger enters the support footprint while the TCP descends; a 4 cm drop over 18 cm cleared, 6-6.5 cm hit.
- Reach ceiling over the tower centre (x 0, y about -0.115..-0.125): pointing straight down about z 0.895-0.905 (arm and approach dependent); a 10 deg roll or pitch (sign varies) reached 0.903-0.935. Roof carry needs clear_z about 0.93.
- Release with gripper 0.6 kept the plank clamped (gap 0.0448); full open needed.
- Two-arm middle-board grip: TCPs at x +-0.105 or wider got through; +-0.10 or closer collided at link4 in 6 episodes.
- Change in r1: tools/build_tower transfer()/transfer_both() (vertical, level, final straight legs; tilt retry; turn-in-place fallback) and notes pointing to them.
- To verify next round: does the executor call transfer for every crossing; steps per transfer vs hand-written moves (budget: successes used 760-894 of 1050); whether 20 deg tilts at release leave the plank or roof seated; whether clear_z choices from the docstring formula are right (look at lowest z in the Carries table).

- Keyframes were cut with `extract/keyframes.py` as of 15:2x on 2026-10-27, before the `before` moment was added; the first hold starts at about 1 s (`first_hold_start_s`), so at most one pre-hold frame is missing per demo. `demo_stats.json` is from the current `extract/demo_stats.py` (same sample and categorical counts as the earlier run).
