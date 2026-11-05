# fill_pen_holder

## Task card

Instruction: Hold the pen holder with one hand, place all pens into it with the other hand, then put it back down.

Description: There is a pen holder and several pens. The robot needs to grasp the pen holder with one hand, use the other hand to place the pens into the holder one by one, and finally put the filled pen holder back on the table.

Demo data source: Teleop

| Score | Condition |
|---|---|
| 0 | No pen is correctly inserted into the pen holder. |
| 10 | Any one pen is correctly inserted tip-up into the upright pen holder. |
| 25 | Any two pens are correctly inserted into the pen holder. |
| 40 | Any three pens are correctly inserted into the pen holder. |
| 90 | All four pens are inserted into the upright pen holder, but the robot has not returned to origin yet. |
| 100 | All four pens are inserted, the pen holder is upright, and the robot returns to origin. |

## Throughout

- The hand on the pen holder's side of the table holds the holder from pickup to put-down; the other hand (the pen hand) picks and inserts all four pens, one at a time, while the holder stands on the table in the holder hand.
- The pens are two thick markers, each with a clip on its cap, and two slim pens, each with a clip at one end. Every pen goes in standing, clip end on top. Insert the two markers first, then the two slim pens.
- Plan before moving: robo.move(..., dry_run=True) tells whether a pose and its path work, at no cost in steps. A refused pose is not run: change the plan (another yaw, tilt, height, or grip point) rather than sending the same numbers again.
- Near objects move in straight lines (path="line"); to cross the table, lift first. Move empty-handed at speed 2, holding the holder or a pen at speed 1, and the last few centimetres into or onto something at 0.5.
- The finger gap (robo.status()["result"]["arms"][arm]["gap"]) tells what the fingers hold: about 0 after closing means they closed on nothing; a gap that falls to about 0 while carrying means it slipped out. Look where it went (robo.obs()) before going on.
- A pen takes about 120-170 steps. Before starting the next pen check steps_left: with fewer than about 230 left, put the holder down and finish; the pens already in still count.

## Subgoals

### S1 Hold the pen holder
Done when: the holder stands upright on the table in front of the robot, on the holder hand's side of the middle, held by the holder hand.
How:
- Locate the holder (center_xyz, top_z, bottom_z, grasp_yaw). It is six-sided: grip it across two opposite flat faces at mid height, z = (top + bottom) / 2, with the hand nearly level and tipped a little down, rpy [75, 0, yaw]; of the yaws grasp_yaw + k x 60 take the one nearest straight ahead (refused: tip [60, ...] or [45, ...]).
- Gripper 1; go to 10 cm back along the fingers from the grip point (path="auto"), come in straight (path="line") until the grip point is on the holder's axis, gripper 0, check the gap (not about 0).
- Lift it 3 cm, carry it upright (the wrist turned about the vertical only, never tipped) at speed 1 to the holding pose: x = 0.12 (right hand) or -0.12 (left hand), y = -0.06, and lower it straight down until it stands on the table. Keep holding it.
- Note for later: the opening's centre is the holder hand's TCP (x, y); the rim is (top - grip z) above that TCP; the holder's base is (grip z - bottom) below it.

### S2 Insert the four pens
Done when: all four pens stand in the holder clip end up, and the pen hand is open.
How, for each pen (one pen per run_python program):
- Locate the pen (center_xyz, top_z, length_m, yaw_deg) and decide from the head image which end has the clip; (dx, dy) = the unit direction from the pen's centre to its clip end.
- Grip: across the pen, a third of its length from the clip end (near its middle: held by a far end, a pen turns and slips out), the gripper pointing down and tipped 15 deg: rpy [15, 0, ya] with ya = atan2(-dx, dy) in degrees. With this yaw, turning the hand later to roll 105 (15 + 90) brings the clip end up; with yaw ya + 180, roll -75 (15 - 90) does. Gripper 0.4; 4 cm above the grip point, then straight down to the pen's centre height, gripper 0, check the gap, straight up 6 cm.
- A pen the pen hand cannot grip where it lies (every yaw and tilt refused): grip it wherever it can, set it down 10 cm nearer this hand, and grip it again properly.
- Stand it up where you picked it, 5 cm higher: rpy [105, 0, y2] (or [-75, 0, y2] after a grip at yaw ya + 180), with y2 the first that dry_run accepts for the whole way to the opening. Left hand: for roll 105 try -90, -60, -120, -45, -30, 0, -150; for roll -75 try 90, 60, 120, 45, 30, 180, 150. Right hand: the same lists with every sign flipped. The pen now hangs below the TCP by about two thirds of its length. Turning a held pen shifts it in the fingers: look at the pen hand's wrist image and, if needed, locate the pen's lower end before going on.
- Carry it level at speed 1 to above its spot with the pen's lower end 3 cm above the rim, wait 6 steps for it to stop swinging, then straight down at speed 0.5 until the lower end is 2-4 cm inside the rim (never the fingers lower than 7 cm above the rim; do not press). Let go there: opened at the rim, a pen tips out.
- Spots: the first pen in the middle of the opening, the next ones 8 mm from it on a free side. For the slim pens, and whenever a pen stopped short, look at the opening in the head image and the pen hand's wrist image: aim at the free part.
- Let go: open only 1.2 cm wider than the pen, wait 4 steps and read the gap after closing again: fingers shut means the pen dropped in; still holding means its lower end stands on a pen already in: lift 2 cm, shift 1 cm toward the free part and lower again. Then open fully and rise 10 cm.
- Look in the head image that it stands in the holder.
Watch for:
- The fingers closed on nothing → gripper 0.4, up 3 cm, locate the pen again and go down again.
- A pen fell beside the holder or onto the table → locate it and pick and insert it again.
- The holder hand never lets go before S3.

### S3 Put the holder down and finish
Done when: the holder stands upright on the table with all four pens in it, and both arms are back at the start pose.
How:
- Lower the holder straight down until its base stands on the table, gripper 1, back the hand out 8 cm along its fingers and up 5 cm, then robo.home() in the same program.
Watch for:
- Holder left leaning after release → grip it again and stand it straight before robo.home().

## Done checklist

All items are needed for the full score.

- C1 All four pens are inside the pen holder.
- C2 Every pen stands in the holder with its clip end up and its other end at the bottom.
- C3 The pen holder stands straight upright on the table.
- C4 Both grippers are open.
- C5 Both arms are back at the start pose.
