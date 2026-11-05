# put_bottles_into_dustbin

## Task card

Instruction: Pick up the bottles and throw them into the dustbin, using handover when needed.

Description: There are four bottles on the table, and they may be either standing or lying down. A dustbin is placed beside the table. The robot needs to pick up the bottles and throw them into the dustbin. Because of the shifted table layout, bottles on the right side require a handover between the two hands before being discarded.

Demo data source: Teleop

| Score | Condition |
|---|---|
| 0 | No bottle is placed into the dustbin. |
| 10 | Any one bottle is inside the dustbin, and the gripper is open. |
| 25 | Any two bottles are inside the dustbin. |
| 40 | Any three bottles are inside the dustbin. |
| 100 | All four bottles are inside the dustbin and the robot returns to origin. |

## Throughout

- The dustbin stands beside the table on your left: only the left hand drops bottles into it. A bottle the left hand cannot take all the way, the right hand first sets down at a free spot in the front middle of the table, and the left hand takes it from there (no handover in the air).
- One hand moves at a time. The task tools do each bottle in one call and choose the hand, the grasp and the relay spot with robo's planner before anything moves. They move empty-handed at speed 2 and holding a bottle at 1.5; for this task that overrides the robo reference's advice to carry slowly.
- Import them with: from tools.put_bottles_into_dustbin.park import park; from tools.put_bottles_into_dustbin.bin_bottle import bin_bottle.
- A bottle in the dustbin counts only while both grippers are open; bin_bottle leaves both open. Never leave a hand closed.
- Do not wait, look_at or go back to the start pose before the fourth bottle is in the dustbin: every step goes to the next bottle.

## Subgoals

### S1 Look once
Done when: you hold a locate result of the dustbin and of each of the four bottles.
How:
- In one program: d = robo.locate("black dustbin") from the start pose (only the head camera sees it: needs_second_view is expected), then park(robo, bin=d["result"]). The parked arms hide nothing of the table and each wrist camera sees its half, so locate measures every bottle in two views: no look_at.
- Look at the images (robo.obs()), then locate the dustbin again and each bottle, by words that tell them apart (colour, cap; a hint pixel from the head image when two look alike).
- Keep the dustbin's result as it is, also when it says needs_second_view: its opening is wide, and bin_bottle then uses approx_xy_range.

### S2 One call per bottle
Done when: all four bottles are inside the dustbin and both grippers are open.
How:
- Leftmost bottle first (nearest the dustbin), then the next to its right: r = bin_bottle(robo, bottle=<its locate result>, bin=<the dustbin's result>, text=<the words that found it>, others=<locate results of the other bottles still on the table>).
- Several calls may go in one program; check r["ok"] after each and stop the program at the first failure.
Watch for:
- missed, dropped or move_failed → locate that bottle again (it may have moved or fallen; a dropped one may lie on the table or already be in the dustbin) and call bin_bottle again with the new result.
- no_plan → locate it again and call again; if it fails again, do the other bottles first and come back to it.
- no_budget → robo.home() right away.
- A bottle not seen in the dustbin after a drop → look on the table and around the dustbin; the inside of the dustbin is dark.

### S3 Finish
- Right after the fourth bottle is in the dustbin: robo.home().

## Done checklist

All items are needed for the full score.

- C1 All four bottles are inside the dustbin.
- C2 Both grippers are open.
- C3 Both arms are back at the start pose.
