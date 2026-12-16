# press_by_number: to verify in simulation (optimizer only)

Sources: `demo_stats.json` (all 100 demos, scripted DataGen) and `views/` (10 demos: 2523 by strata, 2508, 2511, 2507, 2548, 2513, 2501, 2591, 2594, 2554 by random fill, seed 0; questionnaire answered by Claude Opus 5.5 subagents, one per demo, 2026-10-26). `views/pilot/2523.json` was the trial of the first questionnaire and is not counted.

## Settled by round 1 training runs (seed 0, 10/10 success)

- Press counting: the executor cannot count from images (the fist hides the cap; 6/10 episodes were unsure whether the first press counted, L1 and L2 pushed again deeper after lifting and only got the count right by luck). Validation (lead): 2/10 failed by one extra press each, an approach that ended on the cap plus "check again"/"add one" note items. Round 1 moves all pressing into tools/press_by_number/press_times.py, counting by its loop.
- Fist depth: TCP target from top_z - 0.007 to top_z + 0.001 (top_z from locate) registered every push; the TCP stops near top_z + 0.005..0.007 against the cap whatever the target. press_times aims at top_z - 0.0024 (fingertips 1 cm below the top).
- Lift-off: TCP 2.2 cm (no wait, L8) to 3.7 cm (wait 5) above top_z released every press. press_times lifts to 3.5 cm, no wait.
- Speed: down at 0.5 (most runs) and at 1.0 (L8) both counted.
- Cards: read correctly from the head camera in 10/10.
- Button positions were the same in all 10 training layouts (red about x -0.15 and 0, blue about 0.15, y -0.17, top_z 0.792-0.795); only the card numbers changed.
- Parking: right arm at x 0.24-0.35, z 0.9 before the left arm pressed the middle red button (10/10); the one collision (L8) was a move_both with the right arm only at x 0.22.

## Open

- Does press_times get used in every episode, with no hand-made pushes besides it? (next digest: robo move calls ending at or below top_z + 0.01 outside press_times.)
- Step cost of press_times on the highest card numbers (about 15 steps per press expected).
- locate needs_second_view at the start: executors solved it with arms pointing down above the buttons, hints or height=; a small measuring tool may save turns if it recurs.
