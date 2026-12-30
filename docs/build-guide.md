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

1. Cut one of the four 300 mm 2020 extrusions into two short vertical uprights for the rear gantry columns; keep the other three at 300 mm (two base rails and one X gantry beam).
2. Assemble the base frame using printed corner plates and the rear-left outside corner bracket (`r3_18_outside_corner_bracket_x1.stl`) with M5 T-nuts and bolts.
3. Verify the frame sits flat and square on the bench before tightening.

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

1. **Upper nozzle holder (`r3_08c`):** Press-fit the 0.4 mm hardened steel MK8 nozzle into the 6.2 mm hex boss of `r3_08c_upper_nozzle_holder_x1.stl`. Install the **2x uxcell F693ZZ flanged ball bearings** (3 mm ID x 8 mm OD x 4 mm) onto the M3 axles (upper fixed bore F3 and lower slotted bore F4) to guide the wire cleanly into the nozzle mouth at the desired entry angle, then bolt `r3_08c` to `r3_08d`.
2. **Lower ceramic guide (`r3_09`):** Glue `r3_09d_ceramic_guide_sleeve_x1.stl` onto the outer race of the **608-2RS full ceramic bearing** (do not glue to the inner race). Mount the bearing on an M8x25 or M8x35 bolt in `r3_09_lower_underpass_arm_x1.stl` using a matched pair of `r3_09e_inner_race_spacer_*.stl` spacers (1.0 to 5.4 mm) to align the cutting wire dead vertical beneath the upper MK8 nozzle.
3. **Rear pulleys and take-up:** Mount the two `r3_09b_rear_abs_pulley_x2.stl` pulleys along the return path. Bolt the 12 V 5840-31ZY worm gear motor to `r3_10_worm_takeup_bracket_x1.stl` (M4 bolts), slide `r3_10d_direct_drive_takeup_spool_x1.stl` onto the 8 mm double-D shaft (it passes directly through the 20 mm bracket bore), and bolt `r3_10` to `r3_08`.

![Upper Nozzle Holder Rev 3.8w2](drawings/r3_08c_rev38w2.png)

## 7. Unified 3-Board Enclosure (`r3_17a` / `r3_17b`, Rev 3.8z6)

1. Print `r3_17a_unified_enclosure_base_x1.stl` and `r3_17b_unified_enclosure_lid_x1.stl` in ABS (~153 g combined, 30% gyroid, 8 mm outer brim, no supports).
2. Mount the base to the rear 2020 columns via the four 3.4 x 9.4 mm rear mounting slots.
3. Thread M3 screws directly into the 2.6 mm printed pilots (no drilling): Logic/Pico perfboard (left bay, 12 mm standoffs, 64 x 40.5 mm holes), Power perfboard (middle bay, 12 mm standoffs, 64 x 40.5 mm holes, MOSFET heatsink at top), and Arduino Uno + CNC Shield V3 (right bay, 10 mm standoffs).
4. Drop the 12 V DC PWM motor speed controller into the Logic bay (retaining tabs in the lid hold it in either orientation; external yellow knob protrudes through the lid). Assemble the +12 V busbar studs through the lid counterbores using 0.88 mm ring terminals.
5. Clip the 50 W 10 ohm aluminum resistor onto the rear 2020 extrusion using `r3_16_resistor_clip_x1.stl` for heatsinking.
6. Close `r3_17b` with four M3 screws into the four T-junction lid posts (two top, two bottom).

![Unified Enclosure Rev 3.8z6 Sections](drawings/enclosure_rev38z6.png)
