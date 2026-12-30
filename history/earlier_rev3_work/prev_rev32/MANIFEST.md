# Desktop Wire EDM Rev 3.2 manifest (cut 2020 columns, stationary wire supply, electronics detail)

Rev 3.1 is backed up in _prev_rev31/ (67 top-level files), the landscape Rev 3 in _prev_landscape/. Frame: X right, Y rear, Z up, all mm. Printed in ABS, support-free orientations (overhang check at 8 mm). STLs are held for the designer's approval; nothing has been sent to the print coordinator.

## What changed from Rev 3.1
1. **Beam posts are cut 2020 extrusions.** Two rear columns, 108.0 mm each (Z 20 to 128), cut from ONE spare 300 mm bar: 216 mm used, 84 mm offcut, 2 full 300 mm spares left (5 bars in the frame, 8 owned, 1 cut, 2 spare). Joined with the printed 60 x 60 x 5 T-plates (top and bottom of each column, front side) and the new printed rear gussets r3_02a / r3_02b, which also carry the Logic and Power enclosures, so the gussets are both brackets and enclosure mounts. r3_01 beam posts and r3_08b are deleted.
2. **Wire supply is stationary.** The spool sits on the new rear shelf (r3_17 bracket on the beam front T-slot, r3_17b spool cradle) at X 289, Y 428, Z 198. The wire runs spool to fixed pulley F1 (X 284, Y 316), along Y 311 / Z 180 parallel to the X travel (the only span that stretches with X), then to F2 (C-frame saddle), the hanger hole in r3_08, F3 on r3_08c, and drops plumb into the upper guide. Fleet angle is 0.000 deg at F1/F2/F3 at every X (horizontal-groove pulleys on a line parallel to the travel); the only fleet is at the spool barrel, 8.13 deg worst case over the 112 mm leg to F1 (axial wander +-16 mm); layer-height drift gives at most 2.81 deg out of plane at F1. Wire audit: 105 poses, 0 overlaps, plumb 0.000 deg, tightest wire gap 1.1 mm.
3. **Electronics detail (viewer layers Enclosures / Electronics / Wiring / Labels).** With the enclosures hidden the Page shows everything inside both boxes and every connection, color coded.

## Electronics detail
- **Logic box (r3_13 base + r3_14 lid, scene names p13 / p14):** 5 x 7 cm perfboard on four 8 mm printed stand-offs (the board sits at Y 363.0), Raspberry Pi Pico on header sockets with USB facing the box USB window, TC4420EPA in a DIP-8 socket, sense divider, three terminals (12 V in, gate + GND out, sense leads).
- **Power box (r3_11 base + r3_12 lid, scene names p11 / p12):** 5 x 7 cm perfboard, two 4.7 uF film capacitors (32 x 18 x 27), SR5200 diode, IRFP250N with a finned heatsink, four terminals (DROK in, gate in, resistor, spark out + sense tap).
- **50 W 10 ohm aluminium resistor:** on four 8 mm stand-offs off the right gusset (X 226.5 to 248, Y 358 to 369, Z 46 to 96) in free air.
- **Also modelled:** 12 V 2 A supply and 12 V distribution block (bench, rear left), 12 V diaphragm pump (left bench).
- **Wiring** (cables_rev3.py, exits through the 48 degree comb slots of the boxes): DROK + / - twisted pair (red/black) to the Power board; gate + GND twisted pair (yellow/white) Logic to Power; sense pair (cyan) spark tap to Logic divider; spark pair (red/black) to the split point, then the red (+) bow to the workpiece clamp and the black (-) bow to the upper brass wire guide; pink pair to the 10 ohm resistor; orange 12 V pairs from the distribution block to the CNC Shield blue 12-36 V terminal, the Logic board, the worm gear motor (slack bow rides the C-frame) and the pump; green 4-core to the X stepper (34 mm NEMA17), blue 4-core to the Y stepper (48 mm NEMA17). Lengths in mm (min to max over the travel): gate_gnd 322 to 322, sense_pair 325 to 325, psu_pair 313 to 313, spark_red 319 to 320, spark_black 259 to 260, v12_worm 613 to 614, mot_x 233 to 233, mot_y 585 to 585.

## Envelope (unchanged)
- Cut envelope **149 (X) x 107.5 (Y) x 54 (Z) mm**. Wire X travel 74 to 223, table Y travel 45 to 152.5, cut height Z 41 to 95. Plate blank 170.6 x 107.5 x 20.
- Dual-supported Y U-table (MGN12H left, 608-ZZ roller yoke right), DROK PSU behind the rear bar, Uno + CNC Shield tray r3_15, 48 mm Y motor, 34 mm X motor, tank turned CCW with the hose clip outside the wire X range.

## Audit (manifold boolean volumes, wire kerf vs blank excluded)
- Real overlaps (structure, internal electronics, columns, spool shelf, wire path): 0.000 mm3 at nominal, 4 extremes and the 10 x 10 grid (101 poses), for both the big-plate and small-part crossbar layouts.
- Cables (swept envelopes vs every part and each other, including slot exits of both boxes): 0 overlaps at nominal, 4 extremes and the 101-pose grid; no cable taut. Junctions (stubs meeting a pair) and terminal screws are the only exempt contacts.
- Wire plumbness: 0.000 deg max tilt over 106 poses; nozzle and bearing axis offset from the wire 0.000 mm.
- Tightest non-mated clearances:
- screwY vs nutY_flange: 0.19 mm
- screwY vs nutY_body: 0.19 mm
- screwX vs nutX_flange: 0.19 mm
- screwX vs nutX_body: 0.19 mm
- tank_rim vs p09: 0.30 mm
- bar_R vs p06: 0.60 mm
- tank_rim vs p05: 0.70 mm
- tank_rim vs p06: 0.70 mm
- p05 vs p08c: 0.80 mm
- tank vs p09: 0.93 mm
- p13 vs p08: 1.00 mm

## Printed parts (23 pieces, about 491 g ABS total)
| file | qty | extents (mm) | print orientation | vol cm3 | est ABS g each | watertight, 1 body | overhangs > 8 mm |
|---|---|---|---|---|---|---|---|
| r3_02a_rear_gusset_left_x1.stl | 1 | 148 x 98 x 10 | yfront | 71.6 | 40.9 | yes | none |
| r3_02b_rear_gusset_right_x1.stl | 1 | 148 x 100 x 10 | yfront | 73.6 | 42.1 | yes | none |
| r3_04y_y_rear_end_block_trimmed_x1.stl | 1 | 34 x 62 x 53 | yrear | 16.5 | 9.4 | yes | none |
| r3_05_y_left_riser_bridge_x1.stl | 1 | 85 x 66.7 x 48 | yfront | 79.9 | 45.7 | yes | none |
| r3_05b_y_nut_tower_x1.stl | 1 | 18 x 18 x 23 | xface | 2.5 | 1.5 | yes | none |
| r3_06_y_right_roller_yoke_riser_bridge_x1.stl | 1 | 110 x 70.4 x 60 | yfront | 120.1 | 68.7 | yes | none |
| r3_07_stationary_u_table_x1.stl | 1 | 187.6 x 120 x 8 | flat | 40.7 | 23.3 | yes | none |
| r3_07b_edge_clamp_bar_x2.stl | 2 | 9 x 24 x 6 | flat | 1.1 | 0.7 | yes | none |
| r3_07c_small_part_crossbar_x1.stl | 1 | 170.6 x 20 x 8 | flat | 22.0 | 12.6 | yes | none |
| r3_08_moving_c_frame_carriage_x1.stl | 1 | 57 x 124 x 48 | xface | 68.7 | 39.3 | yes | none |
| r3_08c_upper_nozzle_holder_x1.stl | 1 | 40.5 x 92.1 x 20 | xface | 20.6 | 11.8 | yes | none |
| r3_08d_upper_arm_x1.stl | 1 | 48 x 162 x 40 | upside | 162.6 | 93.0 | yes | none |
| r3_08e_x_nut_tower_x1.stl | 1 | 18 x 18 x 28 | yfront | 3.3 | 1.9 | yes | none |
| r3_09_lower_underpass_arm_x1.stl | 1 | 121 x 154.5 x 20 | xface | 36.2 | 20.7 | yes | none |
| r3_17_spool_shelf_bracket_x1.stl | 1 | 139 x 36 x 36 | xface | 71.4 | 40.8 | yes | none |
| r3_17b_spool_cradle_x1.stl | 1 | 60 x 36 x 47 | flat | 22.1 | 12.6 | yes | none |
| r3_09b_rear_abs_pulley_x2.stl | 2 | 22 x 22 x 7 | flat | 2.2 | 1.3 | yes | none |
| r3_09d_ceramic_retainer_flange_x2.stl | 2 | 26 x 26 x 1.8 | flat | 0.7 | 0.4 | yes | none |
| r3_10_worm_takeup_bracket_x1.stl | 1 | 66 x 60 x 10.2 | yrear | 12.8 | 7.3 | yes | none |
| r3_15_uno_cnc_shield_tray_x1.stl | 1 | 86 x 70 x 11 | flat | 24.8 | 14.2 | yes | none |

Print times and queue: the print coordinator has not been contacted. Hold for the designer's approval.

## Not printed / bought
Cut 2020 columns (2 x 108 mm from one spare bar), M5 T-nuts and screws for the T-plates and gussets, M3 heat-set inserts for the spool shelf and cradle, 5x7 cm perfboards x2, Pico, TC4420EPA, 4.7 uF film caps x2, SR5200, IRFP250N + heatsink, 50 W 10 ohm resistor, 12 V 2 A supply, 12 V distribution block, 12 V pump, wire spool, 623 pulleys.

## Files
render_rev3.py and rev3_side_and_top_profile.png, render_elec.py (rear electronics check render), elec_rev32.py (boards and components), cables_rev3.py, scene_rev3.py, build_rev3.py, r3_lib.py, audit_*.py and audit_*.json, export_viewer_scene.py, build_page.py (+ page_patch31.py, page_patch32.py), rev3_page.tsx.
