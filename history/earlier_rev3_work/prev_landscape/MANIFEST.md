# Desktop Wire EDM Rev 3 manifest

Moving-wire C-frame (X) on the rear beam, stationary 3-sided U-table (Y), dual-supported. Rev 2 files in ../rev2 are untouched.
Frame: X right, Y rear, Z up. All mm. Printed in ABS, support-free orientations (overhang check at 8 mm).

## Envelope
- Cut envelope: **170 (X) x 82 (Y) x 54 (Z) mm**. Wire X travel 70 to 240, table Y travel 56 to 138 (82 mm), cut height Z 41 (ledge top) to 95 (lower nozzle tip).
- Y proof: the submerged lower arm stem hugs the rear wall at Y 241.2 (no holes in the acrylic), ribs from Y 239, so the part rear edge is at most Y 237.5. The table front bar (16 mm) plus 1.5 mm kerf clearance must clear the front wall, so the bar stays at Y >= 56. Wire Y = 155.5 = 56 + 17.5 + D and 155.5 + D <= 237.5 give D = 82.
- X: the wire moves, so X is 1x. The rim clip at X 252 to 267 (the print coordinator's tank clip) stops the stem past X 240. Moving that clip would free about 20 mm more.

## Audit (manifold boolean volumes, wire kerf vs blank excluded)
- Real overlaps: 0.000 mm3 at nominal, at all 4 X/Y extremes, and over a 10 x 10 pose grid (plate blank), plus the small-part crossbar variant (extremes, 10 x 10 grid).
- Wire plumbness: 0.000 deg max tilt over 106 poses; nozzle and bearing axis offset from the wire 0.000 mm.
- Tightest non-mated clearances at extremes:
- screwY vs nutY_flange: 0.19 mm (at wire X 165, table Y 97)
- screwY vs nutY_body: 0.19 mm (at wire X 165, table Y 97)
- screwX vs nutX_flange: 0.19 mm (at wire X 165, table Y 97)
- screwX vs nutX_body: 0.19 mm (at wire X 165, table Y 97)
- tank_rim vs p09: 0.30 mm (at wire X 165, table Y 97)
- bar_R vs p06: 0.60 mm (at wire X 165, table Y 97)
- tank vs clamp0: 0.61 mm (at wire X 240, table Y 56)
- tank vs clamp1: 0.61 mm (at wire X 240, table Y 56)
- tank vs cjack0: 0.63 mm (at wire X 70, table Y 56)
- tank vs cjack1: 0.63 mm (at wire X 70, table Y 56)
- tank_rim vs p05: 0.70 mm (at wire X 240, table Y 138)
- Files: audit_rev3.json, audit_plate_*.json, audit_small_*.json (scripts: audit_rev3.py, audit_final.py).

## Printed parts (22 pieces, about 376 g ABS total)
| file | qty | extents (mm) | print orientation | vol cm3 | est ABS g each | watertight, 1 body | overhangs > 8 mm |
|---|---|---|---|---|---|---|---|
| r3_01_beam_post_x2.stl | 2 | 108 x 40 x 30 | yfront | 59.1 | 33.8 | yes | none |
| r3_02a_rear_standoff_strip_90mm_x1.stl | 1 | 10 x 20 x 90 | xface | 17.1 | 9.8 | yes | none |
| r3_02b_rear_standoff_strip_100mm_x1.stl | 1 | 10 x 20 x 100 | xface | 19.1 | 10.9 | yes | none |
| r3_05_y_left_riser_bridge_x1.stl | 1 | 85 x 55.5 x 48 | yfront | 73.4 | 42.0 | yes | none |
| r3_05b_y_nut_tower_x1.stl | 1 | 18 x 18 x 23 | xface | 2.5 | 1.5 | yes | none |
| r3_06_y_right_roller_yoke_riser_bridge_x1.stl | 1 | 110 x 69.2 x 60 | yfront | 119.3 | 68.2 | yes | none |
| r3_07_stationary_u_table_x1.stl | 1 | 240 x 96 x 8 | flat | 46.4 | 26.5 | yes | none |
| r3_07b_edge_clamp_bar_x2.stl | 2 | 12 x 24 x 6 | flat | 1.6 | 0.9 | yes | none |
| r3_07c_small_part_crossbar_x1.stl | 1 | 225 x 20 x 8 | flat | 29.5 | 16.9 | yes | none |
| r3_08_moving_c_frame_carriage_x1.stl | 1 | 57 x 108 x 48 | xface | 62.8 | 35.9 | yes | none |
| r3_08b_supply_spool_yoke_x1.stl | 1 | 56 x 35 x 51 | upside | 23.0 | 13.1 | yes | none |
| r3_08c_upper_nozzle_holder_x1.stl | 1 | 40.5 x 92.1 x 20 | xface | 21.1 | 12.1 | yes | none |
| r3_08d_upper_arm_x1.stl | 1 | 48 x 136.5 x 24 | upside | 70.4 | 40.3 | yes | none |
| r3_08e_x_nut_tower_x1.stl | 1 | 18 x 18 x 28 | yfront | 3.3 | 1.9 | yes | none |
| r3_09_lower_underpass_arm_x1.stl | 1 | 95.5 x 154.5 x 20 | xface | 29.5 | 16.9 | yes | none |
| r3_09b_rear_abs_pulley_x2.stl | 2 | 22 x 22 x 7 | flat | 2.2 | 1.3 | yes | none |
| r3_09d_ceramic_retainer_flange_x2.stl | 2 | 26 x 26 x 1.8 | flat | 0.7 | 0.4 | yes | none |
| r3_10_worm_takeup_bracket_x1.stl | 1 | 66 x 60 x 10.2 | yrear | 12.8 | 7.3 | yes | none |

Print times and queue: hand these STLs to the print coordinator; not estimated here.

## Reused from Rev 2 (unchanged)
03_nema17_end_mount x2, 04_608zz_end_block x2, 11 to 14 boxes (power and logic on the rear structure, no ears), 01 corner plates x4. The 02 T-plates are not used.

## Hardware
8x 300 mm 2020 bars (5 used in the frame, uncut), 2x 300 mm MGN12H rails and blocks, 2x Tr8x2 300 mm screws and nuts, 2x 5-to-8 mm couplers, 2x NEMA17, 608-ZZ bearings with M8 bolts (right-side roller pair plus end blocks), 1x 608-2RS ceramic guide bearing, MK8 nozzles (lower power-feed nozzle exposes M6 thread for washer, ring terminal and nut), 12 V 60 RPM worm motor, M3 hardware for clamps and T-nuts.

## Deviations to know about
- Beam is carried by 2 printed posts (r3_01), not 300 mm 2020 columns.
- The right 608-ZZ roller leg function moved into the table yoke r3_06.
- The front bar cannot sit under the cut path, so the part sits behind it and rests on both side ledges (7 mm each). Small parts use the crossbar r3_07c and an overhanging cut region.
- Right-side X travel needs the rim clip relocated to go beyond X 240.

## Other files
render_rev3.py and rev3_side_and_top_profile.png (side section and top plan with dimensions), export_viewer_scene.py, viewer_scene.json, build_page.py and rev3_page.tsx (interactive Page), scene_rev3.py, build_rev3.py, r3_lib.py.
