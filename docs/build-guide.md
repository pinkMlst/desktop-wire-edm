# Sub-Assembly Build Guide

Build the Desktop Wire EDM one sub-assembly at a time, dry-fitting each stage before moving on. All structural 3D-printed joints use **M3 captive nuts** with bolt stack-ups within **M3 x 20 mm**.

## 1. Test Fit Coupons

Before printing the full frame, print the two calibration coupons in `cad/stl/coupons/`:
- `r3_m3_nut_slot_coupon_x1.stl`: Verify M3 hex nuts (~5.43 mm AF) press cleanly into the 5.8-5.9 mm slots.
- `r3_test_mk8_nozzle_coupon_xface.stl`: Verify the 0.4 mm hardened steel MK8 nozzle seats snugly in the 6.2 mm AF hex pocket.

## 2. Dielectric Tank (Stationary)

1. Cut the 3 mm clear cast acrylic sheets to form the stationary tank floor and four walls.
2. Dry-fit the panels square, tape the outside seams, and bond with Aqueon aquarium silicone sealant.
3. Cure for at least 24 hours and leak-test with plain water before filling with deionized (DI) water.

## 3. 2020 V-Slot Base Frame and Uprights

The current CAD joins the 2020 extrusion with 3D-printed flat plates and M3 sliding T-nuts. The plates are printed, not purchased metal joining plates.

1. Prepare the seven frame members shown in the CAD. Use four full 300 mm 2020 bars for the base and one full 300 mm bar for the X gantry beam. From a sixth 300 mm bar, cut **two vertical columns to 108 mm each**. This uses six 300 mm bars in total. If you bought two 4-packs, two full bars remain spare.
   - The columns were not bought separately. Both come from the same 300 mm stock. Two 108 mm cuts use 216 mm, leaving about 84 mm of offcut, less the material removed by the saw.
   - The designer recalled the vertical columns as about 120 mm. The Rev 3.8z8 model is 108 mm (from Z 20 mm at the top of the rear base bar to Z 128 mm at the bottom of the X beam). If the machine is already built, measure its existing columns before cutting anything.
   - Cut with a miter guide so both ends are square to the bar. Deburr the ends inside and outside. Lay the two columns side by side and check that they are the same length, then check each cut end with a square on two adjacent faces.
2. Print the joining parts flat on the bed:
   - 4 x [01 L corner plates](../cad/stl/01_2020_corner_plate_x8.stl), 60 x 60 x 5 mm, each with five 3.4 mm M3 holes.
   - 6 x [02 T-plates](../cad/stl/02_2020_t_plate_x6.stl), 60 x 60 x 5 mm, each with five 3.4 mm M3 holes. These six T-plates join the vertical columns to the base and to the X beam.
   - 1 x [r3_18 outside corner bracket](../cad/stl/r3_18_outside_corner_bracket_x1.stl), a 6 mm thick L, 58 x 96 x 19.5 mm.
3. Before joining the bars, slide the M3 T-nuts into the slots from the open ends, including the T-nuts needed later for the motor mounts, rails, and enclosure. These frame connections use 54 M3 sliding T-nuts, 50 M3x10 bolts, and 4 M3x12 bolts.
   - Load each column before closing its ends: 2 T-nuts in the front slot for the lower front T-plate, 2 in the front slot for the upper front T-plate, 2 in the rear slot for the lower rear T-plate, and 2 more in the rear slot for the enclosure.
   - Each T-plate also uses 3 T-nuts in a horizontal bar: 6 in the front slot and 6 in the rear slot of the rear base bar, and 6 in the front slot of the X beam.
4. Lay out the four base bars and attach one L corner plate under each of the four corners, using 5 x M3x10 bolts and sliding T-nuts per plate (20 total). Measure both base diagonals; adjust until they are equal, then check each corner with a square.
5. Fit the r3_18 outside corner bracket on the outside faces of the rear-left base corner with 4 x M3x12 bolts and sliding T-nuts, two into the left bar and two into the rear bar.
6. Stand the two 108 mm columns on the rear base bar with their lower ends resting directly on it. Align the front and rear faces with the rear bar. Put the column centers **130 mm apart**: each center is 85 mm from its nearest end of the rear bar, which leaves 75 mm of bar outside each column and a 110 mm gap between the columns. Place the X gantry beam across their tops. Attach the T-plates loosely:
   - 2 upper front T-plates, joining the columns to the beam.
   - 2 lower front T-plates, joining the columns to the rear base bar.
   - 2 lower rear T-plates, joining the columns to the rear base bar.

   Use 5 x M3x10 bolts and sliding T-nuts per T-plate (30 total): 3 bolts into the horizontal bar and 2 into the column. The r3_18 outside corner bracket only reinforces the rear-left base corner and does not connect to the columns. There are no upper rear T-plates.
7. With the base on a flat bench, hold a square against the front face and the side face of each column to check that it is at 90 degrees to the base in both directions. Check that both ends of each column sit flush against the rear bar and the beam, with no gaps, and that the columns remain 130 mm apart at the bottom and at the top. Check that the X beam is level.
8. Tighten the T-plate bolts gradually, alternating between the two columns, and recheck the spacing and squareness. Tighten only enough to hold the printed plates without cracking them.

## 4. Y-Axis Drive Stage and Workpiece U-Table

1. Mount the Y-axis MGN12H 300 mm rail to the drive-side base 2020 extrusion using M3 screws and T-nuts.
2. Attach `r3_03y_y_motor_mount_x1.stl` at the front and `r3_04y_y_rear_end_block_trimmed_x1.stl` at the rear. Install the Y NEMA 17 stepper, 5-to-8 mm flexible coupler, and Tr8x2 lead screw.
3. Install the Tr8x2 anti-backlash nut into `r3_05b_y_nut_tower_x1.stl` and bolt it to `r3_05_y_left_riser_bridge_x1.stl` on the MGN12H carriage.
4. Bolt the workpiece U-table (`r3_07_stationary_u_table_x1.stl`) onto the Y riser bridge. Add `r3_07b_edge_clamp_bar_x2.stl` (and `r3_07c_small_part_crossbar_x1.stl` for small blanks) as needed.

> [!WARNING]
> **Active Issue (Y idler removed in Rev 3.8z7):** Do **not** install r3_06. It was removed from the current assembly because it bound against the frame and twisted the drive side r3_05. The archived parts are in `history/removed_y_idler_r3_06/`. The Y table is supported by the drive side r3_05 only, so it is a one-sided cantilever and is somewhat flimsy: cutting and flushing forces twist it. The proposed fix is a second Y stepper and leadscrew on the idler side. See the README Known Issues and issue #1.

## 5. X-Axis Gantry and Moving C-Frame

1. Mount the X-axis MGN12H 300 mm rail to the upper gantry 2020 beam.
2. Install `r3_03x_x_motor_mount_x1.stl`, the X NEMA 17 stepper, 5-to-8 mm coupler, and Tr8x2 lead screw.
3. Bolt `r3_08_moving_c_frame_carriage_x1.stl` to the X MGN12H block and attach `r3_08e_x_nut_tower_x1.stl` with the second Tr8x2 anti-backlash nut.
4. Bolt `r3_08d_upper_arm_x1.stl` and `r3_09_lower_underpass_arm_x1.stl` to the carriage using M3 captive nuts.
5. Seat the supply spool cradle (`r3_08f_spool_cradle_x1.stl`) onto the carriage saddle using 2x 5x16 mm steel dowel pins and its rear M3 tie bolt.

## 6. Wire Path: Upper Nozzle, Lower Ceramic Guide, and Take-Up

1. **Upper nozzle holder (`r3_08c`):** Press-fit the 0.4 mm hardened steel MK8 nozzle into the 6.2 mm hex boss of `r3_08c_upper_nozzle_holder_x1.stl`. Install the **2x uxcell F693ZZ flanged ball bearings** (3 mm ID x 8 mm OD x 4 mm) onto the M3 axles (upper fixed bore F3 and lower slotted bore F4) to guide the wire cleanly into the nozzle mouth at the desired entry angle, then bolt `r3_08c` to `r3_08d`. Use r3_08c Rev 3.8w4. The F4 axle adjusts from Y 170.40 to 175.00 mm; at Y 175.00 it sits directly below F3. At that rear end, wire clearance to the column is 1.25 mm with F693ZZ bearings and 0.25 mm wire, but only 0.10 mm with 623 pulleys and the modeled 0.8 mm supply wire.
2. **Lower ceramic guide (`r3_09`):** Glue `r3_09d_ceramic_guide_sleeve_x1.stl` onto the outer race of the **608-2RS full ceramic bearing** (do not glue to the inner race). Mount the bearing on an M8x25 or M8x35 bolt in `r3_09_lower_underpass_arm_x1.stl` using a matched pair of `r3_09e_inner_race_spacer_*.stl` spacers (1.0 to 5.4 mm) to align the cutting wire dead vertical beneath the upper MK8 nozzle.
3. **Rear pulleys and take-up:** Mount the two `r3_09b_rear_abs_pulley_x2.stl` pulleys along the return path. Bolt the 12 V 5840-31ZY worm gear motor to `r3_10_worm_takeup_bracket_x1.stl` (M4 bolts), slide `r3_10d_direct_drive_takeup_spool_x1.stl` onto the 8 mm double-D shaft (it passes directly through the 20 mm bracket bore), and bolt `r3_10` to `r3_08`.

![Upper Nozzle Holder Rev 3.8w4](drawings/r3_08c_rev38w4.png)

## 7. Unified 3-Board Enclosure (`r3_17a` / `r3_17b`, Rev 3.8z9)

1. Print `r3_17a_unified_enclosure_base_x1.stl` and `r3_17b_unified_enclosure_lid_x1.stl` in ABS (170.58 g combined, 30% gyroid, 8 mm outer brim, no supports). The outer size is 180.0 x 58.2 x 86.0 mm.
2. Mount the base to the rear 108 mm 2020 columns via the four 3.4 x 9.4 mm rear mounting slots, using 4 M3 bolts and M3 sliding T-nuts, two per column.
3. Thread M3 screws directly into the 2.6 mm printed pilots (no drilling): Logic/Pico perfboard (left bay, 12 mm standoffs, 64 x 40.5 mm holes), Power perfboard (middle bay, 12 mm standoffs, 64 x 40.5 mm holes, MOSFET heatsink at top), and Arduino Uno + CNC Shield V3 (right bay, 10 mm standoffs).
4. Drop the 12 V DC PWM motor speed controller into the Logic bay (retaining tabs in the lid hold it in either orientation; external yellow knob protrudes through the lid). Assemble the +12 V busbar studs through the lid counterbores using 0.88 mm ring terminals.
5. The 50 W 10 ohm aluminum resistor sits at the rear-left corner of the rear 2020 extrusion for heatsinking. **Rev 3.8z8 has no hold-down for it**, because its mounting ears do not line up with the bar top slot. Do not power the 60 V supply until the resistor is securely mounted. See [#9](https://github.com/pinkMlst/desktop-wire-edm/issues/9).
6. Close `r3_17b` with four M3 screws into the four T-junction lid posts (two top, two bottom).

![Unified Enclosure Rev 3.8z9 Depth](drawings/r3_17_uno_depth_rev38z9.png)
