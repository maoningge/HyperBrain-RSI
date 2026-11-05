# deposit_coin

## Task card

Instruction: Pick up the coin from the holder and insert it precisely into the coin bank.

Description: There is a coin placed on a holder and a coin bank. The robot needs to pick up the coin and accurately insert it into the slot of the coin bank.

Demo data source: DateGen

| Score | Condition |
|---|---|
| 0 | The coin is not lifted. |
| 20 | The coin is lifted at least 8 cm. |
| 100 | The coin bounding box is inside the coin bank slot region, and the robot returns to origin. |

## Throughout

- One tool does the task: call coin_to_bank(robo). It finds the coin and the slot in the camera images, plans the route with robo's planner, picks the coin (gripping it again in place when it slid back into its holder, or slid so far down between the fingers in the first two centimetres up that it would fall out on the way), hands it over in the air when the bank-side arm cannot reach it, drops it through the slot and sends both arms to the start; the episode then ends by itself.
- The coin counts only once it has fallen through the slot into the bank's body and both arms are back at the start; the grippers are not scored.
- The coin is a small gold disc standing on its edge in a little white holder; the slot is a dark slit on top of the pink pig's back, running along the pig's body.
- Grip the coin by its top part with the fingers on its two faces, gripper pointing down; a coin gripped only at its very top slid out while lifting.
- The gripper gap reads 0 on a held coin as on an empty gripper, and a coin left standing or leaning on its holder also shows between the fingertips from above: the coin is held only when it rose with the hand. Raise the hand a little and look again: a held coin stays at the same place in the wrist image, one left below shifts.
- A coin lying flat on the table, or leaning far over on its holder, cannot go into the slot any more. Never bring the fingertips down where the coin touches its holder: they land on the holder.
- Line the coin up with the slot while it is still well above the bank: from straight above, the fingers across the slot, the coin's middle over the slot's middle. Lower it only straight down, only when lined up.
- A coin whose edge touches the bank's back beside the slot slides up between the fingers and then lies on the back when released: never carry it sideways low over the bank, never lower it off the slot.
- Measure the slot from a wrist image that shows all of it clear of the fingers and the coin; half of the slot hidden behind the coin gives a wrong middle.
- The arm that let go of the coin goes straight back to the start pose; the step budget is short, so no pauses and no moves just to look.
- Task tools: `from tools.deposit_coin.coin_to_bank import coin_to_bank`; `from tools.deposit_coin.drop_in_slot import drop_in_slot`.

## Subgoals

### S1 Put the coin in with the tool
Done when: the episode has ended, or coin_to_bank returned.
How:
- r = coin_to_bank(robo), as the first robot call of the episode, both arms at the start.
- Error coin_not_found or coin_not_seen → find the coin in the head image (a small gold disc in a white holder near the robot), take xy = robo.point_at("head", u, v) on it and call coin_to_bank(robo, coin_near=xy).
- Error bank_not_found → locate the pig with other words and call coin_to_bank(robo, bank=that locate result).
- Error missed_coin or lost_coin → look at the images: the coin stands in its holder → call coin_to_bank again; it lies flat on the table or leans on its holder → S3.
- Error coin_flat → S3: the coin lies flat or leans on its holder; the tool already tried once to lift it when it lay clear of the holder and enough steps were left, and sent both arms to the start.
- Error slot_not_seen or slot_not_measured, or refused in a "drop" phase, with the coin still held → robo.point_at on the slot's middle in the holding arm's wrist image, then drop_in_slot(robo, arm, slot_xyz=that xyz).
- Error coin_on_bank, or ok True while the episode goes on → look at the wrist image: nothing gold on the bank → S3; the coin stands stuck in the slot → S2; it lies on the bank → S3.
Watch for:
- Error refused in a "pick" or "handover" phase → result phase and log say where; look at the images, finish that part by hand the same way (fingers on the coin's faces, gripper pointing down when it reaches the bank), then drop_in_slot.

### S2 (only when the coin stands stuck in the slot) Push it in
Done when: no gold shows in the slot.
How:
- Close the gripper, turn the fingers across the slot, bring the fingertips straight down onto the coin's top edge from just above it and press it down into the slot, then lift straight up.

### S3 Finish
- Both arms to the start pose (robo.home()); the grippers may stay as they are.

## Done checklist

All items are needed for the full score.

- C1 The coin has fallen through the slot into the coin bank, with no part of it left in the slot or on the bank's top.
- C2 Both arms are back at the start pose.
