# make_kong: hand-over design (optimizer only)

Round 1 revision (after the lead's note): the drawn tile is handed over in the air with the demos'
poses; the table relay (old stand_tile) is retired. Files cannot be deleted from this seat and the
guard wants one public function per tool file, so stand_tile.py now only chains hand_over and
place_tile (no motions of its own).

## Tile frame

- Stack tile `mahjong9_0` starts with qpos (w,x,y,z) = (0, .707, .707, 0): 180 deg about (1,1,0)/sqrt2,
  so local x -> world +y, local y (the tile's "up", checked by is_axis_up) -> world +x, local z (face)
  -> -z. On the stack the long axis runs along x and the top end points to +x.

## Chain of poses (rpy convention R = Rz(yaw) Ry(pitch) Rx(roll); pointing = -R[:,2], closing = R[:,0])

- Draw, left [42,0,0]: pointing (0,.67,-.74), closing +x. Tile up = +closing; face (-z) in gripper
  axes (p,c,t) = (.74, 0, -.67).
- Hand-over, left [90,0,-90]: pointing +x, closing -y, t = +z. Tile up = -y (horizontal, top toward
  the robot); face = (.74, 0, -.67): toward the lower right (matches the lead's description).
- Right [-45,-45,180]: pointing (-.5,.707,-.5), closing (-.707,0,.707) ~ -face: fingers on face and back.
  Tile up in right gripper axes (c, t, -p) = (0, .707, .707).
- Place, right [r,0,90]: up_world = .707 (sin r - cos r, 0, sin r + cos r): vertical at r = 45.
  The demos' rounded 49 would leave the tile 4 deg off vertical (judge allows 7), so place_tile solves
  roll/pitch from the measured poses at the hand-over (hold.up) instead of using 49. Face -> -y
  (toward the robot) at yaw 90; yaw does not change the tilt, so yaw is the free fallback for reach.
- hold.center = R_right^T (left_tcp - right_tcp) at the hand-over; place_tile subtracts it so the
  tile centre, not the TCP, lands on the slot (covers the right stopping up to 2 cm short).

## Clearances (by hand, not simulated)

- Left [90,0,-90] at the meeting point: gripper body at or above the TCP (pointing never upward
  during the turn), tile hangs to TCP - ~2.8 cm; meeting height top + 6 cm keeps both above the tops.
- Right fingers vs left fingers at the meeting point: left pads at the tile's short ends (|dy| ~3.2
  cm), right pads on face/back within |dy| < 1 cm; the right's upper finger passes the left's near
  finger ~2 cm above it on the way in. The planner's arm-arm clearance may still refuse: hand_over
  then stops up to 2 cm short (hold.center absorbs it) or reports right_blocked.
- Draw [42,0,0]: fingertips end 5 mm past the tile centre in +y and 6 mm below its middle; the
  far stack starts 2.5 cm away in +y.

## Forearm sweeps (why "never carry a sideways gripper through the row")

Training (no tools): L1 396, L3 454, L5 394, L8 492 carried the held tile with the gripper horizontal
at TCP z 0.835-0.865 across or along the row line; the flange 15 cm behind the TCP swept 4-11 tiles.
L4 305 knocked 10 tiles during a move_both in S4. In hand_over the left is horizontal only at top + 6 cm
and its body stays at or above the TCP.

## Unverified (watch in the next digest)

- Reach: left [90,0,-90] at (-0.05, -0.15, ~0.89); right [-45,-45,180] there and at its pre-grasp
  8 cm back along its fingers; right [45,0,90] at the slot from top + 6 cm down to table + L/2.
  Training showed left [90,0,-90] reachable at (0.08..0.14, -0.06, 0.86).
- Whether the combined carry+turn moves ("line") are accepted or fall back to turn-in-place.
- Steps: look 45 + push ~140 + take ~50 + hand_over ~95 + place ~55 + wait 60 = ~445 of 600.
