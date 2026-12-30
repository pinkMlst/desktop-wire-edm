# Desktop Wire EDM Rev 3.1 manifest (portrait tank + benchtop electronics)

Moving-wire C-frame (X) on the rear beam, stationary 3-sided U-table (Y), dual-supported. The landscape Rev 3 is backed up in _prev_landscape/. Rev 2 files in ../rev2 are untouched.
Frame: X right, Y rear, Z up. All mm. Printed in ABS, support-free orientations (overhang check at 8 mm). STLs are held for the designer's approval; nothing has been sent to the print coordinator.

## Envelope
- Cut envelope: **149 (X) x 107.5 (Y) x 54 (Z) mm**. Wire X travel 74 to 223, table Y travel 45 to 152.5 (107.5 mm), cut height Z 41 (ledge top) to 95 (lower nozzle tip).
- Plate blank 170.6 x 107.5 x 20 (X range 64.7 to 235.3 on the ledges). Largest round stator that fits the depth: about 107 mm OD (a 108 mm OD stator can have its bore and slots cut, since they sit well inside the 107.5 mm reach, but not an OD skim pass).
- Y proof (portrait): the stem hugs the rear wall; the stem return wire is at Y 281.2 (rear lip 286.5 minus 5.3). The part rear edge stays 3.7 mm short of it (ribs start 2.2 before, plus 1.5 mm gap). The part front edge is 17.5 mm behind the table front bar (16 mm bar plus 1.5 mm), and the bar stays at Y >= 45 (front wall). With the wire at Y 170: D = ((281.2 - 3.7) - 17.5 - 45) / 2 = 107.5.
- X proof: the left limit (wire X 74) is the 08c nozzle holder vs the left riser (fails at 73.5, clears at 74). The right limit (wire X 223) is the black wire lead vs the right riser bridge (fails at 223.5, clears at 223). Side ledge inner edges (72.2 and 227.8) and strap clamps also clear the wire over the full range.

## Tank orientation and hose clip
- Tank is 200 (X) x 252.4 (Y) outside, centred X 150, Y 165.8. Base butt joint flipped: clear interior 300 along Y (48 mm margin around the tank), 260 along X (60 mm margin). All 300 mm bars and rails uncut.
- Tank and the print coordinator's rim rotated 90 degrees. Both directions were run over the full Y travel against the stem and both risers.
- **CCW chosen.** Hose clip at X 55.55 to 68.37, Y 253.2 to 267.8, Z 87.7 to 99.9. It is 5.63 mm outside the wire X range (74 to 223), so it never blocks the wire. Clearances over the full travel: stem (r3_09) 11.29 mm, left riser 16.7 mm, stem return wire 16.21 mm, blank 26.7 mm. The clip overlaps the blank footprint by 3.67 mm in plan only above Z 87.7 (blank top is Z 61), so it never touches a part.
- CW: the clip lands at X 231.6 to 244.5, Y 63.8 to 78.4 and hits the right riser r3_06 in 12 poses. Rejected.

## Benchtop electronics (Rev 3.1, all stationary)
- **DROK 0-60 V 8 A bench PSU**, 215 x 115 x 50 (metal cage), on its own feet on the bench behind the rear 2020 bar: X 52 to 267, Y 352 to 467, Z -5 to 45, directly under the Logic and Power boxes (box bottoms at Z 89 and 96). Front panel (display, V/I knobs, + post at X 232, - post at X 250) faces the rear (+Y). The 110/220 V switch is on the left side face (X 46 to 52, Y 395 to 421). Nearest structure: post_L and post_R 7.0 mm, bar_Rr and the rear corner plates 12.0 mm, bar_R 34.5 mm. The nearest moving part is 65.8 mm away over the nominal and 4 extreme poses.
- **Uno + CNC Shield V3 + 2 A4988** on the new printed tray r3_15 (86 x 70 x 4 mm plate, 4 bosses d7 x 7, M3 self-tap, 4 corner mounting holes d4.5, prints flat, no supports): tray X -45 to 41, Y 357 to 427, Z -5 to 6; the stack tops out at Z 32.2 (A4988 heatsinks). USB-B and DC jack face -X (left), the shield 12-36 V screw terminal is at the same end. Uno hole pattern 13.97/2.54, 15.24/50.8, 66.04/7.62, 66.04/35.56. Nearest structure: bar_Rr and the rear left corner plate 17.0 mm, post_L 20.3 mm, bar_L 37 mm. It sits behind the X motor and left of the PSU (gap 11 mm to the PSU); the nearest moving part is 74.5 mm away.
- Motors updated to the real ones: Y axis NEMA17 48 mm body (reaches Y -60), X axis NEMA17 34 mm body (reaches X -46).
- Cable routes (viewer layer Electronics and Wiring; source cables_rev3.py; cable length is constant, the bow height adapts to the pose):
  1. Gate + GND twisted pair, Logic Board right wall to Power Board left wall, 119 mm, U-drop in the 10 mm gap between the boxes.
  2. DROK + (red) and - (black), 182 mm each, from the front posts up and forward over the PSU top into the Power Board bottom.
  3. Twisted red + black 18 AWG spark trunk, 78 mm, Power Board right wall to a static split point at X 276, Y 300, Z 112 (right of post_R, under the beam).
  4. Red (+) branch to the right clamp screw head on the table: 320 mm incl. the bow, 398 mm Power Board to screw; bow follows the 107.5 mm Y travel (bow height 37 to 103 mm).
  5. Black (-) branch to the upper nozzle lead top (Z 176): 260 mm incl. the bow, 412 mm Power Board to the nozzle contact with the existing 74 mm nozzle riser; bow follows the 149 mm X travel (bow height 31 to 83 mm).
  Spark leads route at Z 112 to 122, above p06 (Z 118) by 2.6 mm and below the supply spool flange (Z 126) by 3.0 mm, never taut anywhere in the travel.
- Cut length: leads are about 40 and 41 cm routed, so cut them at about 45 cm each to leave room for ring terminals and strain relief.

## Audit (manifold boolean volumes, wire kerf vs blank excluded)
- Cables (swept envelope = strand radius + twist offset, 12-sided tubes vs every part, plus cable vs cable): 0 overlaps at nominal, 4 extremes and the 101-pose grid; no cable taut at any pose. Tightest cable gaps: spark_red to p06 2.6 mm, spark_black to the supply-spool yoke p08b 2.6 mm, spark_red to the supply spool 3.0 mm, spark_trunk to post_R 3.2 mm, spark_black to p08c 3.3 mm, spark_red to clamp 4.0 mm, to the tank rim 5.5 mm.
- Real overlaps: 0.000 mm3 at nominal, at all 4 X/Y extremes, and over a 10 x 10 pose grid (101 poses), for both the big-plate and small-part crossbar layouts.
- Wire plumbness: 0.000 deg max tilt over 106 poses; nozzle and bearing axis offset from the wire 0.000 mm.
- Tightest non-mated clearances:
- screwY vs nutY_flange: 0.19 mm (at wire X 150, table Y 99)
- screwY vs nutY_body: 0.19 mm (at wire X 150, table Y 99)
- screwX vs nutX_flange: 0.19 mm (at wire X 150, table Y 99)
- screwX vs nutX_body: 0.19 mm (at wire X 150, table Y 99)
- tank_rim vs p09: 0.30 mm (at wire X 150, table Y 99)
- bar_R vs p06: 0.60 mm (at wire X 150, table Y 99)
- tank_rim vs p05: 0.70 mm (at wire X 150, table Y 99)
- tank_rim vs p06: 0.70 mm (at wire X 223, table Y 152)
- p05 vs p08c: 0.80 mm (at wire X 74, table Y 152)
- tank vs p09: 0.93 mm (at wire X 223, table Y 152)
- p13 vs p08: 1.00 mm (at wire X 150, table Y 99)
- Files: audit_rev3.json, audit_plate_*.json, audit_small_*.json (scripts: audit_rev3.py, audit_final.py).

## Arm stiffness (hand calc, ABS E = 2200 MPa, per newton at the nozzle or bearing)
| | landscape | portrait |
|---|---|---|
| upper arm r3_08d section | 20 x 24, L 86.5 | 24 x 40, L 112 |
| upper arm vertical / lateral deflection (um per N) | 4.3 / 6.1 | 1.7 / 4.6 |
| lower arm r3_09 under-pass length | 76.5 | 102 (plus right rail X 7.5..10, Z 1.5..8) |
| lower arm bending alone (um per N, vertical) | 5.7 | 12.9 |
| lower arm incl. stem lean (um per N at bearing) | 482.4 (ribs 2.5 wide) | 860.2 (ribs now 5 wide) |
The 3.2 mm stem plate is the flexible link. The stem lean is limited at the rear by the acrylic wall (1.8 mm gap at the floor, 0.93 mm at the narrowest at the right limit). Keep wire tension low (a couple of newtons at most), or add an aluminium stiffener along the stem later.

## Printed parts (24 pieces, about 456 g ABS total)
| file | qty | extents (mm) | print orientation | vol cm3 | est ABS g each | watertight, 1 body | overhangs > 8 mm |
|---|---|---|---|---|---|---|---|
| r3_01_beam_post_x2.stl | 2 | 108 x 40 x 30 | yfront | 59.1 | 33.8 | yes | none |
| r3_02a_rear_standoff_strip_90mm_x1.stl | 1 | 10 x 20 x 90 | xface | 17.1 | 9.8 | yes | none |
| r3_02b_rear_standoff_strip_100mm_x1.stl | 1 | 10 x 20 x 100 | xface | 19.1 | 10.9 | yes | none |
| r3_04y_y_rear_end_block_trimmed_x1.stl | 1 | 34 x 62 x 53 | yrear | 16.5 | 9.4 | yes | none |
| r3_05_y_left_riser_bridge_x1.stl | 1 | 85 x 66.7 x 48 | yfront | 79.9 | 45.7 | yes | none |
| r3_05b_y_nut_tower_x1.stl | 1 | 18 x 18 x 23 | xface | 2.5 | 1.5 | yes | none |
| r3_06_y_right_roller_yoke_riser_bridge_x1.stl | 1 | 110 x 70.4 x 60 | yfront | 120.1 | 68.7 | yes | none |
| r3_07_stationary_u_table_x1.stl | 1 | 187.6 x 120 x 8 | flat | 40.7 | 23.3 | yes | none |
| r3_07b_edge_clamp_bar_x2.stl | 2 | 9 x 24 x 6 | flat | 1.1 | 0.7 | yes | none |
| r3_07c_small_part_crossbar_x1.stl | 1 | 170.6 x 20 x 8 | flat | 22.0 | 12.6 | yes | none |
| r3_08_moving_c_frame_carriage_x1.stl | 1 | 57 x 124 x 48 | xface | 68.9 | 39.4 | yes | none |
| r3_08b_supply_spool_yoke_x1.stl | 1 | 56 x 35 x 51 | upside | 23.0 | 13.1 | yes | none |
| r3_08c_upper_nozzle_holder_x1.stl | 1 | 40.5 x 92.1 x 20 | xface | 21.1 | 12.1 | yes | none |
| r3_08d_upper_arm_x1.stl | 1 | 48 x 162 x 40 | upside | 162.5 | 93.0 | yes | none |
| r3_08e_x_nut_tower_x1.stl | 1 | 18 x 18 x 28 | yfront | 3.3 | 1.9 | yes | none |
| r3_09_lower_underpass_arm_x1.stl | 1 | 121 x 154.5 x 20 | xface | 36.2 | 20.7 | yes | none |
| r3_09b_rear_abs_pulley_x2.stl | 2 | 22 x 22 x 7 | flat | 2.2 | 1.3 | yes | none |
| r3_09d_ceramic_retainer_flange_x2.stl | 2 | 26 x 26 x 1.8 | flat | 0.7 | 0.4 | yes | none |
| r3_10_worm_takeup_bracket_x1.stl | 1 | 66 x 60 x 10.2 | yrear | 12.8 | 7.3 | yes | none |
| r3_15_uno_cnc_shield_tray_x1.stl | 1 | 86 x 70 x 11 | flat | 24.8 | 14.2 | yes | none |

Print times and queue: the print coordinator has not been contacted. Hold for the designer's approval. r3_15 is the only new printed part in Rev 3.1; all other STLs are unchanged.

## Reused from Rev 2 (unchanged)
03_nema17_end_mount x2, 04_608zz_end_block x2 (X beam ends), 11 to 14 boxes, 01 corner plates x4. The 02 T-plates are not used. r3_04y is a trimmed 04 block for the rear Y end (it clears the through bar_L).

## Hardware
2x 300 mm MGN12H rails and blocks, 2x Tr8x2 300 mm screws and nuts, 2x 5-to-8 mm couplers, 2x NEMA17, 608-ZZ bearings with M8 bolts, 1x 608-2RS ceramic guide bearing, MK8 nozzles, 12 V 60 RPM worm motor, M3 hardware for clamps and T-nuts. 2020 bars all 300 mm, none cut.

## Deviations to know about
- Beam is carried by 2 printed posts (r3_01), not 300 mm 2020 columns.
- Side ledges are 7.5 mm (was 12) and the front bar 16 mm wide (was 21) so the wire can reach X 74 without cutting the ledge.
- The front bar cannot sit under the cut path, so the part sits behind it and rests on both side ledges.

## Other files
render_rev3.py and rev3_side_and_top_profile.png, export_viewer_scene.py, viewer_scene.json, build_page.py and rev3_page.tsx (interactive Page), scene_rev3.py, build_rev3.py, r3_lib.py, stiffness.py/json, orient_check.py/json.
