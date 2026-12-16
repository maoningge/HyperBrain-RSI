# make_kong: to verify in simulation (optimizer only)

Sources: `demo_stats.json` (all 100 demos, episodes 1400–1499, scripted DataGen), `views/` (10 demos, see the end of this file), `scoring.md`, and the official GPT-6-Astra rollouts (HF `Solomonz/roboprobe-astra-rollouts`, seed 0, 50 layouts, read 2026-10-27; their prompt carried a RoboProbe task recipe that already named the replacement tile and the right-end slot).

- Why agents score 0 here: Astra (recipe in hand) 0/50; GPT-5.5 0/50 (mostly model errors, not informative). In the Astra give-up reasons, most episodes claim the three tiles were pushed flat and fail afterwards: the replacement tile slipped or was dropped during a long one-arm carry across the row, the carry or placement knocked non-matching tiles over, the cross-body reach was refused by the planner or landed far off, and the step budget ran out (several also reserved steps to return home, which this task does not need). These are self-reports; check with our own logs.
- Whether our cuRobo primitives can push a standing tile at its upper part so it tips away and lands face up, without tilting the neighbours past the judge's 7°; the gap between tiles is about 0.001 m, so a push that moves the tile sideways at all touches its neighbour. Measure a closed-fist push and a one-finger push.
- The handover: the demos hand the tile from the left to the right gripper in the air. Check our two-arm move can do this without a collision stop, and how many steps it costs compared with a one-arm reach across the table.
- Placement accuracy: the slot tolerance is 0.015 m and upright within 7°. Check whether locate + move put the tile there on the first try, or whether a wrist-camera alignment is needed.
- Step budget: 600 steps, of which the opponent's discard takes 58–60 (the robot has to send actions for the opponent to move). The demos use 366–394. Count our steps per subgoal in the first runs.
- Telling the stacks apart: only the top tile of the stack nearer the robot is scored. Check that the executor can tell nearer from farther in the head view (the stacks are close together and both green backs up).
- Reading faces: in the views the discard's face was readable in a wrist view in 9/10 and in the head view in 1/10, and the row's faces only partly in the head view (10/10). Check what our wrist cameras show at the start pose, and whether a wrist-camera look costs steps.
- The query ("invalid robot motion") cannot fire by our FK estimate of the opponent arm; confirm once from the logged opponent pose (if deploy.py logs it) rather than relying on it.
- Issue #52: the pair next to the slot is not checked for upright. Log how often our placement knocks it, in case the issue is fixed.
- The right arm's path from the handover to the slot is not captured in the keyframes (5/10 behind the row, 3/10 over it, 2/10 unclear), and the tile's pose at the handover varies (flat 3, tilted 4, upright 2, unclear 1). Check which path and pose our two-arm moves manage without touching the standing row.

Round 1 answers (seed-0 training runs, see design.md):
- Pushing: a closed fist pointing down, TCP ~2 cm below the tops, pushed from ~4 cm before to ~3.5 cm past the row line, tipped all three face up in 9/10 runs; the one failure aimed at the wrong tiles (head-pixel positions one tile off). Answered; now push_over + row_layout.
- In-air hand-over: left [90,0,0] (pointing +y, short-ends grip) + right [0,0,90] from above held the tile 2/2, but leaves it on its side; standing it at the slot needs a sideways right gripper, refused there. Replaced by the table relay (stand_tile).
- Step budget: all 10 runs called done() early; median ~300 steps used before touching the stack.

Round 1 revision (lead's note; seed-0 digest ran the old notes without tools, 0/10, every run
pushed the tiles and then lost the drawn tile in a hand-over or a carry; 10/10 called done() early):
- Table relay retired (lead's run: regrip closed on nothing, 134 steps). In-air hand-over with the
  demos' poses (hand_over), placement with the demos' tilted wrist (place_tile). See design.md.
- Push changed to the lead's fist [0,0,90], pull back before lifting (L8 and the lead's run could not
  lift at the far end of a push), arm by table side, demos' tilted push and other arm as fallbacks.
- Draw changed to the demos' [42,0,0] approach along the fingers (needed for the hand-over geometry).

Open after the round 1 revision:
- Do the hand-over poses plan (move_both line with a 90+ deg wrist turn; right line-in next to the
  left's fingers)? Watch hand_over errors no_pose / right_blocked and came_short in its results.
- Does place_tile's solved roll (45 nominal) stand the tile within the 7 deg? Watch the C3 truth and
  the result's tilt.
- Is the tile's top end really +x on the stack (check against the scoring code's qpos,
  `make_kong.py:195`, or in a run)? An upside-down placement would show it.
- Does row_layout's height retry fix the lead's not_measured on the end tiles?
- Does the executor keep working instead of calling done() early (Throughout item)?

Views: 10 demos, 1423 and 1407 by strata (`first_arm`, `arms_used`, `n_holds_bin`, `simultaneous_hold`), then 1408, 1411, 1448, 1413, 1401, 1491, 1494, 1454 by random fill, seed 0; questionnaire answered by Claude Opus 5.5 subagents, one per demo, 2026-10-27. `views/pilot/1423.json` answered the first questionnaire and is not counted. Changes after the pilot: `purpose` became multi-choice (the right arm both takes the tile and stands it), `push_contact` was dropped (fingers hide the contact), `carried_above_standing_tiles` became `carry_path` with a "behind the row" option, the held tile's orientation is asked at close and at release, and new questions cover the grip on the tile, the stacks' location, the discard being left alone, the near stack's count at the end and the farther stack. Keyframes gained "before" frames every 0.5 s before the first hold, to see the discard.
