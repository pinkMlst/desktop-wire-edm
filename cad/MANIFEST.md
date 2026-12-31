## Rev 3.8w4 (Dec 30 2026): r3_08c single straight cheek front
- Previous public Rev 3.8w2 files are in history/snapshots/before_rev38w4_single_straight_cheek_20261231/.
- Based on the designer's markup. Edited canonical build_rev3.py; scene_rev3.py label updated.
- Removed the intermediate kink and the separate vertical front edge. The entire front of the cheek is one straight line from (Y 168.013, Z 175.422) to (Y 166.007, Z 142.242), tangent to the retained R 7 F3 ear at the top and to the retained R 4 bottom corner (centre Y 170.00, Z 142.00) at the bottom. The upper F3 ear, bottom Z 138.00, R 4 corner and R 2 root fillet are retained. The new straight edge joins the ear directly and smoothly, above which the ear is unchanged.
- F4 slot unchanged: axle center Y 170.40..175.00 at Z 145.0, width 3.40 mm, R 1.7 ends, cut Y 168.70..176.70. Entry angles unchanged: 623 pulleys 8.008 to 14.931 deg; F693ZZ with 0.25 mm wire 6.776 to 13.708 deg.
- Minimum wall 2.518 mm perpendicular to the new front edge, was 2.70 mm. This is above the required 2.0 mm, so the line was not pivoted.
- Rechecked both slot ends. 623 pulleys, full modeled 0.8 mm supply wire: clearance to holder 1.400 mm front and 0.100 mm rear. F693ZZ with 0.25 mm wire: 2.275 mm front and 1.251 mm rear; F693ZZ flange envelope with 0.25 mm wire: 2.275 mm front and 0.500 mm rear. All F3 and F4 pulley and bearing flanges remain 0.400 mm from the cheek, with zero overlap. The pre-existing tight rear clearance near the column remains. The same conservative F693ZZ flange envelope with 0.8 mm display wire still overlaps by 0.004 mm3 at the rear end.
- Machine travel checked at both slot ends at nine positions: no new overlaps.
- r3_08c_upper_nozzle_holder_x1.stl MD5 45a13f17749dd0c10957044894205652 (was dabb85ed250a4ecafdc310d3bf04da29), 26.578 cm3 (was 26.790). Print extents 43.5 x 90.0 x 24.0, orientation and origin unchanged (xface). Watertight, consistent winding, 1 body, no overhangs needing support.
- cad/scripts/build_rev3.py MD5 3bdb0dc7ba44bf7cadd9e2753a7c5034; cad/scripts/r3_lib.py MD5 f0121b434f17acb58d0593f4df6353e2; cad/scripts/scene_rev3.py MD5 774f9e40a4ab2ca0d43f83d6f2831438; cad/viewer/viewer_scene.json MD5 1c6fa5f7eb0a12b2bd6b08a146e06733; cad/viewer/wire_edm_rev35_x_gantry_viewer.html MD5 f37a6de59f90ec6ba265c9d4d65b3aa6.
- Updated the viewer scene and the offline X-gantry viewer.
- Drawing: docs/drawings/r3_08c_rev38w4.png.
- Rev 3.8w4 accepted and printing in Hyper PLA together with lower arm r3_09 Rev 3.8w.

## Rev 3.8w3 (Dec 30 2026): r3_08c straight cheek front and extended F4 idler slot
- Intermediate revision between Rev 3.8w2 and Rev 3.8w4; superseded by Rev 3.8w4.
- Based on the designer's markup. Edited canonical build_rev3.py; scene_rev3.py label updated.
- Cheek X 138.0..147.6, 9.6 mm thick. The curved front blend is replaced by one straight line from the F3 ear at about (Y 168.26, Z 176.90) to the vertical front edge at (Y 166.00, Z 164.00). R 1 concave fillet at the F3 ear and R 1 convex fillet at the vertical front edge. Retained R 4 bottom corner, bottom Z 138.00 and R 2 root fillet.
- F4 axle center range Y 170.40..175.00 (4.60 mm travel), Z 145.0. Rear axle position is directly below the F3 hole at Y 175.00. Slot width 3.40 mm, rounded ends R 1.7; cut extents Y 168.70..176.70.
- Minimum wall around the slot 2.70 mm at the front; 5.30 mm to the bottom; 3.93 mm from the slot to the rear D-column. The slot does not enter the column or the nozzle bore.
- Entry angles: 623 V-groove pulleys 8.008 to 14.931 deg. F693ZZ (8 mm running diameter, 0.25 mm wire) 6.776 to 13.708 deg; F693ZZ flange envelope 7.835 to 14.759 deg.
- Wire clearance to holder with 623 pulleys and the modeled 0.8 mm supply wire: 1.400 mm at the front end, 0.100 mm at the rear end near the column. F693ZZ with 0.25 mm wire: 2.275 mm front, 1.251 mm rear; with the F693ZZ flange envelope, 2.275 mm front and 0.500 mm rear. A conservative F693ZZ flange envelope with 0.8 mm display wire overlaps the holder by 0.004 mm3 at the rear end.
- Checked both slot ends and intermediate positions, and both ends at nine machine positions covering X offsets -70..70 mm and Y offsets -53.75..53.75 mm: no unintended overlaps for the normal 623 and F693ZZ cases. F3 and F4 pulley flanges and F693ZZ bearing flanges remain 0.40 mm from the cheek. Rear-end clearance to the column is tight; check wire tracking before using the full rear end.
- F4 hardware unchanged: 623 V-groove pulley, M3x16, M3 nut and one M3 washer.
- r3_08c_upper_nozzle_holder_x1.stl MD5 dabb85ed250a4ecafdc310d3bf04da29 (was 4a0d73c7da0d273397ffa3a16241ddc3), 26.790 cm3 (was 26.800). Print extents 43.5 x 90.0 x 24.0, orientation and origin unchanged (xface). Watertight, consistent winding, 1 body, no overhangs needing support.
- Updated the viewer scene and the offline X-gantry viewer.
- Drawing: docs/drawings/r3_08c_rev38w3.png.
- Intermediate design, superseded by Rev 3.8w4.

## Rev 3.8z9 (Dec 30 2026): deeper unified enclosure for the Uno stack
- Previous files are in history/snapshots/before_rev38z9_uno_depth_20261230/. Updated the enclosure source following cancellation of the previous enclosure print.
- Rev 3.8z9: the enclosure is 10.0 mm deeper, with an outer depth of 58.2 mm (was 48.2 mm). The rim is Y 395.4 and the lid outside is Y 398.2. The Uno PCB bottom remains at Y 353.2, giving 42.2 mm to the lid underside. The measured Uno stack is shown as a 36.0 mm envelope, with a separate 5.0 mm wire-bend zone that ends 1.2 mm below the lid. The back plate, Uno 10 mm standoffs, Logic/Power 12 mm standoffs, board positions, PWM controller and 2.6 mm pilots are unchanged. Cable ports, partitions, lid bosses, pinch tabs and the lid bus moved 10.0 mm with the rim. The two USB opening floors remain aligned with their fixed connectors. The PWM retaining tabs extend from the new lid back to the unchanged PWM controller. Both flat 18 mm capacitors and the heatsink are at least 20.6 and 21.1 mm below the lid underside, respectively. Sliced ABS: 170.58 g at 30% gyroid (base 129.90 g, lid 40.68 g), 174.30 g at 40%; no supports.
- COMP_H changed from 29.2 to 39.2 mm. Back plate Y 340.0..343.2 unchanged. Uno standoffs remain 10.0 mm; Logic and Power standoffs remain 12.0 mm. All 12 board positions and the PWM controller are unchanged.
- Uno stack envelope: X 179.0..232.34, Z 68.0..136.58, Y 353.2..389.2. Wire-bend zone: Y 389.2..394.2. Lowest lid feature over the Uno footprint is the lid underside at Y 395.4. No lip, tab, insulating divider or lid boss intrudes into that projection. The adjacent bottom lid lip is 0.9 mm outside the footprint, giving 0.9 mm from the wire-bend zone. Both envelopes have no unintended overlaps.
- Partitions now reach Y 383.4; the lowered section under the fixed PWM controller remains Y 367.1. Cable slot floors: top and Y stepper Y 386.4, power entry Y 383.4. Pinch gaps remain 3.4, 3.4, 2.8, 2.8 and 2.7 mm.
- USB-B floor remains Y 353.0 and Pico micro-USB floor remains Y 363.15, aligned with the fixed connectors; both openings extend to the new rim. Neither plug overlaps the base or lid.
- Top cable exits start 46.4 mm from the extrusion face, 32.4 mm beyond the 14 mm X-carriage zone. The Pico plug starts 23.65 mm from the extrusion face. No overlap with external machine parts at the checked travel positions.
- Heatsink: 21.1 mm to lid underside, 7.62 mm to the PWM retaining tab. Flat 18 mm capacitors: 20.6 mm to lid underside; nearest lid feature 13.769 mm. PWM knob/shaft: 15.121 mm to lid. PWM highest point: 11.8 mm below lid underside (11.3 mm reversed); 0.5 mm to its retaining tabs.
- Minimum power-to-Logic gap 11.283 mm (was 5.767); power to Uno stack envelope 7.6 mm. Four lid pilots remain 2.6 mm diameter x 10.0 mm deep at the same T-junction centers; twelve board pilots remain 2.6 x 8.0 mm.
- All six STLs are watertight, consistently wound single bodies. Base-to-lid overlap is zero. Overhang areas are unchanged; slicing at 30% and 40% gyroid produced no supports.
- ABS at 30% gyroid: 170.58 g total, base 129.90 g and lid 40.68 g. At 40% gyroid: 174.30 g total, base 132.35 g and lid 41.95 g. Solid ABS at 1.04 g/cm3: 193.20 g.
- cad/stl/r3_17a_unified_enclosure_base_x1.stl: MD5 fd66aee15dda532366c9e2a3ab1c2fb1 (was 55cfdd78f6274b3154f6809555f8fff9), 140.456 cm3, assembly coordinates, bounds [[60.0, 340.0, 62.0], [240.0, 395.4, 148.0]].
- cad/stl/r3_17b_unified_enclosure_lid_x1.stl: MD5 fe853f16d97fd6005b4f467a54c55ccf (was 86d7b9f253aba09d5c68ec594dda12e8), 45.316 cm3, assembly coordinates, bounds [[60.0, 369.1, 62.0], [240.0, 398.2, 148.0]].
- cad/prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl: MD5 05b187376e78b0de24ba1fa04a34d2e7 (was f65f425720e037f662a7525c0ef24ab6), 41.923 cm3, print orientation, bounds [[62.0, -146.0, 0.0], [238.0, -64.0, 53.0]].
- cad/prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl: MD5 2e2bc48eb24883b12169e3c3db2294be (was 91d4e5af62f822bcd5f90f1858b20da0), 12.412 cm3, print orientation, bounds [[62.0, 64.0, 0.0], [238.0, 146.0, 27.1]].
- cad/prototype_thin_abs/prototype_thin_abs_enclosure_base_x1_world.stl: MD5 7f293ba82ee82789d95b7a0d233220e7 (was 18cbdcc649f014fc7af0ad329789ce05), 41.923 cm3, assembly coordinates, bounds [[62.0, 342.4, 64.0], [238.0, 395.4, 146.0]].
- cad/prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1_world.stl: MD5 4f29f39d5ffd9f82b4aa91bb6ffbd5e2 (was bf6e1a3c060b1869e9f131ef44f09480), 12.412 cm3, assembly coordinates, bounds [[62.0, 369.1, 64.0], [238.0, 396.2, 146.0]].
- Source files: cad/scripts/enclosure37_unified.py and cad/scripts/scene_rev3.py. Viewer MD5 3c2d7ef4fdda4b162eef6c1ba6a3089a.
- Updated viewer_scene.json and regenerated the full machine and open enclosure renders.
- Frame fit check: mounting face Y 340.0 to lid outer face Y 398.2 is 58.2 mm; overall enclosure X 60..240, Y 340..398.2, Z 62..148 (180.0 x 58.2 x 86.0 mm). Clearance to X linear rail 4.0 mm, Y linear rail 59.85 mm, both rear lower T-plates 2.0 mm, and X carriage p08 1.5 mm. Both lower rear T-plates and the X rail sit to the side of the depth axis; the assembly has no modeled obstruction limiting further rearward depth. Fits without further change.
- Drawing: docs/drawings/r3_17_uno_depth_rev38z9.png.
- Rev 3.8z9 has not been printed.

## Rev 3.8z8 (Dec 30 2026): resistor hold-down clip r3_16 removed
- Removed r3_16 at the designer's request from scene_rev3.py (p16), build_rev3.py (build_16 and its STL export entry), and build_summary.json. Removed the clip's M3 x 8 screw (res_screws) and sliding T-nut (res_tnuts) at (45, 330) from elec_rev32.py, along with the related MATED pairs.
- Kept the 50 W RX24 resistor unchanged at its current square position on the rear-left corner of bar_Rr. Since Rev 3.4 this resistor was held only by r3_16; the two ear screws and T-nuts described on older page text belonged to the earlier slanted Rev 3.3 arrangement. In the current position the diagonal ears are at (-19, 319.25) and (21, 340.75), off the bar_Rr top slot centreline Y 330. Retaining the resistor without the clip therefore needs a mounting fix. Earlier preference to keep the resistor in this corner and avoid a diagonal look was preserved.
- The previous overlap between the r3_18 outside corner bracket and the clip's rear hook (286.65 mm3) is now gone. The clip's overlap with bar_Rr is also gone.
- Archived r3_16_resistor_clip_x1.stl and _clip34.py in history/removed_r3_16_resistor_clip/ with README.md and retired definitions. The previous CAD sources are in history/snapshots/before_rev38z8_resistor_clip_20261230/.
- Updated viewer_scene.json. All remaining viewer meshes and all other active STLs are unchanged.
- scene_rev3.py MD5 bb6f7e77ef3a8b412bcc2564d9d7299f; build_rev3.py MD5 f3323c9bedd3c09ef07a04ed59a8531a; elec_rev32.py MD5 c2e5662df5be963dbb1660043b6ea37d; viewer_scene.json MD5 bded669971e7807f91dd7f567c30d1a7.

## Rev 3.8w2 (Dec 30 2026): r3_08c shortened F4 idler slot ()
Snapshot before this change: _archive/pre_ld137w2_short_f4_20261230.zip (MD5 28616ceb09b7cdbc2fb680982d43a74a), containing Rev 3.8w r3_08c, canonical sources, MANIFEST.md, viewers and pages.
- the designer chose the shortened F4 slot. Edited canonical build_rev3.py; scene_rev3.py labels updated. Removed the forward half of the slot; that area is now solid.
- F4 axle center range Y 170.40..174.00 (3.60 mm travel), Z 145.0. Slot width 3.40 mm, rounded ends R 1.7; cut extents Y 168.70..175.70. With the retained 623 V-groove pulleys, nozzle entry is 8.008 deg at Y 170.40 and 13.447 deg at Y 174.00.
- Solid cheek X 138.0..147.6. Front edge moved from Y 161.40 to Y 166.00. Minimum wall around the slot 2.70 mm; 5.30 mm from slot to bottom Z 138.0. Tangent blend from the unchanged F3 ear at (Y 168.0, Z 175.0) to the straight front at Z 162.0, R 4 bottom corner and R 2 root fillet retained. No sharp corners added.
- F4 hardware unchanged: 623 V-groove pulley, M3x16, M3 nut and one M3 washer. Checked both ends and intermediate positions, plus machine travel at both ends: only intended wire contacts. Pulley to cheek axial gap 0.40 mm. Wire to holder 1.400 mm at the front end and 1.103 mm at the rear end.
- Separate check with F693ZZ guide bearings at F3 and F4 (8 mm running diameter, 9.5 mm flange, 4 mm width): bearings and wire clear at both ends; flange envelope gap to holder 0.40 mm. With 0.25 mm wire on the 8 mm running surface, entry would be 6.776 to 12.221 deg.
- r3_08c_upper_nozzle_holder_x1.stl MD5 4a0d73c7da0d273397ffa3a16241ddc3 (was 37f8805b21e0a2def835628d3a6cb194), 26.800 cm3 (was 28.008). Print extents 43.5 x 90.0 x 24.0, orientation unchanged (xface). Watertight, consistent winding, 1 body, no overhangs needing support. Print origin Y is now 164.00; standalone page overlays shifted by -2.60 mm accordingly.
- build_rev3.py MD5 f6a12edfde0849bde115d783c0babef8; r3_lib.py MD5 ba00f4bd0c19b31ba51b33c81962f33f; scene_rev3.py MD5 8b0785cd70a4b8aa56bb0408e622a735; viewer_scene.json MD5 eca0aaf52a5eebd4b4d21a3db89e2c28; offline wire_edm_rev35_x_gantry_viewer.html MD5 920d3c8a7ebb82b02d2d91d9ecef51e7.
- Updated pages: r3_08c 61041f33, master page and X-gantry page.
- Drawing: project files and .pdf.
- Not sent to the print coordinator and not printed.

## Rev 3.8z7 (Dec 30 2026): Y-axis idler side removed; Power capacitors shown flat ()
- Removed the unused Y idler side r3_06 at X about 10, as requested by the designer because of binding. Removed 13 scene items: r3_06, two 608ZZ rollers, two M8 bolts with separate heads, two M8 nuts and four r3_06d spacers.
- No separate idler rail existed; the rollers ran on bar_L. Kept bar_L and the rest of the shared frame, the driven r3_05 side with railY, and the U-table r3_07. The U-table is now supported only by the driven side.
- MATED in scene_rev3.py contained no mate involving r3_06. The two U-table mounting bolts per side were documented but not modelled as separate scene items. Only the r3_05 pair at X 240.3 is now used; the r3_07 holes at X 59.7, Y 142.75 and 174.75 remain unused and unchanged.
- Updated scene_rev3.py and build_rev3.py (removed from active build list), viewer_scene.json, master page page, wire-management page page, enclosure page page, dashboard page, and build_page.py.
- The X-gantry HTML viewer and X-gantry page page contain only the X carriage assembly and neither contained r3_06 nor the Power capacitors; left unchanged. The wire and enclosure pages also did not contain r3_06.
- Archived STL files and dedicated spacer generator: _archive/removed_y_idler_r3_06_20261230/, with README.md. Previous assembly snapshot: before_change.zip in that folder. No files deleted.
- Older dated audit and build reports retain historical references to r3_06; they are not current assembly definitions.
- Power capacitors: both turned to run across the Power board (X), laid flat on the PCB. Each occupies X 130.5..162.5; Z 73.0..91.0 and Z 92.0..110.0. Height remains 18.0 mm above the PCB front (Y 356.8..374.8). This placement clears the Power terminals and mounting screws that the previous capacitor positions overlapped.
- Capacitor clearance to lid: 7.90 mm (first) and 10.60 mm (second); 10.60 mm to the lid underside for both.
- Printed enclosure parts and remaining active part STLs are unchanged.
- scene_rev3.py MD5 59b5f62b119824cb384d7cc92f57fa68; build_rev3.py MD5 9fabd1a559b7ff47d501c6b6930c24a5; viewer_scene.json MD5 58134676d3342394f3e5446f40adfabd; _rev37_enclosure/detail/boards.py MD5 cfba45b6636a70c453f93c9a280caffc.
- Not sent to the print coordinator and not printed.

## Rev 3.8z6 (Dec 30 2026): 12 mm Logic and Power perfboard standoffs, 18 mm capacitors ()
Snapshot before this change: _archive/pre_ld140z6_perfboard12_20261230.zip (Rev 3.8z5 canonical sources, canonical and prototype STLs, MANIFEST.md, viewer_scene.json, and page sources).
- Rev 3.8z6: only the Logic and Power perfboards moved another 2.0 mm toward the lid, onto 12.0 mm standoffs (backs at Y 355.2). These eight standoffs are 7.0 mm outside diameter with a 1.5 mm root fillet. The Uno/shield remain on 10.0 mm standoffs. The lid, rim, outer depth of 48.2 mm, PWM controller, lid-mounted +12 V bus and Uno USB-B opening are unchanged. The Pico micro-USB floor moved from Y 361.15 to Y 363.15; the plug starts 23.65 mm from the extrusion face. The two Power capacitors are now modelled 18.0 mm tall above the PCB front, leaving 10.6 mm to the lid underside. The heatsink is 11.1 mm below the lid underside and 7.62 mm from the nearest lid tab. Minimum power-to-Logic gap is 5.77 mm. The Rev 3.8z5 print files already aligned both USB openings; the earlier display corrections remain.
- USB check of Rev 3.8z5: the actual base and lid STLs already matched both connectors after the 4.0 mm shift. The display was corrected: 51 board components on the enclosure 3D page had been 0.1 mm too close to the lid, and 10 Power components were also displaced sideways. USB coordinates on the wire page were also stale and were corrected.
- Pico micro-USB: 11 x 8 mm plug, centre Y 367.65; opening X 74.5..86.5, floor Y 363.15 to rim Y 385.4. Plug clearance 0.50 to floor and each side, 13.75 to lid underside, 3.00 minimum to the whole lid. Uno USB-B unchanged: 16 x 12 plug centred Y 360.25, opening X 207.1..227.1 from Y 353.0; 1.25 above floor, 2.0 to each side, minimum 1.29 to base.
- Power entry remains a shared open-top cable notch, floor Y 373.4, with unchanged lid pinch gaps. Top and side cable slots remain at floor Y 376.4. Power terminals now end at Y 366.8, 3.0 from the partitions; Logic terminals end at Y 367.1. The +12 V bus is mounted to the lid and stayed in place.
- Capacitors: both Power capacitors changed from 27.0 to 18.0 above the PCB front; Y 356.8..374.8. No separate Logic-board capacitors are modelled.
- Power capacitor X 151.5..169.5: lid underside 10.60, lip 10.43, nearest lid tab 23.65, insulating divider 66.20.
- Power capacitor X 132.5..150.5: lid underside 10.60, lip 10.43, nearest lid tab (power-entry pinch tab) 8.50, insulating divider 47.20.
- Heatsink to lid underside 13.1 -> 11.1; minimum distance to any lid feature 7.62 -> 7.62, to the right PWM retaining tab.
- Closest Logic/Power part to the lid is the Pico micro-USB, 1.75 from the left PWM retaining tab (was 2.73). Pico chip to lid insulating divider 7.70. All Logic and Power terminals are at least 10.85 from the lid.
- Wire-page gate/sense jumper, checked as a 2.0 mm diameter segment over the divider: 8.40 to lid. The simplified 12 V jumper display crosses both bay dividers; this predates Rev 3.8z6. Actual wiring must use the divider slots. The two jumper heights were raised with the boards.
- Minimum power/12 V to Logic air gap 7.57 -> 5.77 (12 V bus bolt to Pico micro-USB), above 4.0. PWM unchanged: to Power 12.28 in original orientation and 6.38 reversed. Closest PWM part is 2.80 from the Pico in the original orientation.
- Eight perfboard standoffs: 7.0 OD, root fillet increased from 1.0 to 1.5. Smallest root gap to another base feature 0.87 (lid boss), 2.15 to dividers. All 12 board pilots remain 2.6 diameter and 8.0 deep with 0.4 entry chamfers, in both canonical and thin prototype bases.
- Standoff stiffness estimate, cantilever ABS E = 2000 MPa, ignoring the beneficial fillet: 694 N/mm at 10.0 and 401 N/mm at 12.0; 1 N lateral load gives 0.0025 mm deflection and 0.36 MPa bending stress at 12.0.
- Solid ABS estimate added: 0.77 g (0.736 cm3 at 1.04 g/cm3). Adding this full amount to the previous sliced totals gives an upper estimate of 153.48 g at 30% and 157.19 g at 40%; not re-sliced.
- No overlap between boards, PWM in either orientation, bus hardware and the canonical enclosure, or between base and lid. No prototype overlap with boards. Existing print orientations retained; no new supports.
- _rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl MD5 55cfdd78f6274b3154f6809555f8fff9, 123.8545 cm3.
- _rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl MD5 86d7b9f253aba09d5c68ec594dda12e8, 44.8462 cm3 (unchanged lid).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl MD5 f65f425720e037f662a7525c0ef24ab6, 37.2854 cm3.
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1_world.stl MD5 18cbdcc649f014fc7af0ad329789ce05, 37.2854 cm3.
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl MD5 91d4e5af62f822bcd5f90f1858b20da0, 12.2242 cm3 (unchanged lid).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1_world.stl MD5 bf6e1a3c060b1869e9f131ef44f09480, 12.2242 cm3 (unchanged lid).
- enclosure37_unified.py MD5 036362fa307cf68e60ea7f49f2d561d5. _prototype_thin_abs/build_prototype_thin_abs.py MD5 c2a288e95fddb6d174f0e30dc1576e88. _rev37_enclosure/detail/boards.py MD5 a56fd28cedb8dbbffe05daa9660c6676. All six STLs watertight, consistent winding, single bodies.
- viewer_scene.json MD5 30ee45d8f628103be4c0896cc5c20ecd. Pages page, page, page and dashboard page updated.
- Drawing: project files and PDF (three pages).
- Not sent to the print coordinator and not printed.

## Rev 3.8z5 (Dec 30 2026): 10 mm board standoffs, enclosure 4 mm deeper ()
Snapshot before this change: _archive/pre_ld140z5_standoff10_20261230.zip (Rev 3.8z4 canonical sources, canonical and prototype STLs, MANIFEST.md, viewer_scene.json, and four page sources).
- Rev 3.8z5: all 12 board standoffs are 10.0 mm tall, with 7.0 mm outside diameter and a 1.0 mm root fillet. The Logic, Power, Uno/shield and PWM boards, all ports, partitions, lid bosses, bus bosses and lid moved 4.0 mm away from the fixed back plate. Board backs are at Y 353.2; the rim is Y 385.4. The PWM knob is now at X 106.5, Y 376.6. Lid screws remain at the same T-junction positions. Perfboard mounting remains 64 x 40.5 mm centre to centre. All 12 board pilots are 2.6 mm diameter and 8.0 mm deep, entirely within the standoffs; the four lid pilots are 2.6 x 10.0 mm. The Pico USB plug now starts 21.65 mm from the extrusion face, and the top cable exits start 36.4 mm away, both beyond the 14 mm X-carriage zone. Heatsink to lid remains 7.62 mm; minimum power-to-Logic air gap is 7.57 mm. PWM to Power is 13.33 mm in orientation A and 8.16 mm reversed. Estimated ABS: 152.71 g at 30% gyroid, 156.42 g at 40%.
- Back plate remains at Y 340.0..343.2; extrusion mounting slots unchanged. Outer depth 44.2 -> 48.2; lid outside Y 388.2.
- Port depths unchanged. Merged Pico USB/X stepper opening unchanged in X, 64.5..86.5. Pico floor Y 357.15 -> 361.15; Uno USB-B floor Y 349.0 -> 353.0; X stepper, Y stepper and X carriage/spark floors Y 372.4 -> 376.4; power entry floor Y 369.4 -> 373.4. No separate barrel-jack wall opening exists; the Uno barrel jack moved with the Uno.
- PWM controller, knob hole, retaining tabs, recess and locally lowered Partition A moved 4.0 together. Lowered Partition A top Y 363.1 -> 367.1; full partitions Y 369.4 -> 373.4.
- Lid is the same lid translated 4.0, including locating lip, pinch tabs, insulating divider and bus bosses. Pinch gaps retained.
- Lid screw centres unchanged: A top (131.0, 143.2), B top (175.6, 143.2), A bottom (118.6, 74.0), B bottom (175.6, 66.8). Lid pilots remain 2.6 x 10.0.
- Thin prototype board pilots increased from 5.6 to 8.0; they now end 2.0 above its inner back plate.
- Standoff stiffness estimate, cantilever ABS E = 2000 MPa, 7.0 OD and 2.6 bore: about 3210 N/mm at 6.0 mm and 694 N/mm at 10.0 mm; 1 N lateral load gives about 0.30 MPa bending stress at the new root before the beneficial root fillet.
- No overlap between boards, PWM in either orientation, bus hardware and the canonical enclosure, or between base and lid. No detected overlap with external scene parts.
- Existing print orientations retained; no new supports. Prototype downward-face area changed only from 211.48 to 211.96 mm2.
- Sliced ABS, four perimeters, gyroid, 8 mm brim, no supports: 30% base 112.48 g + lid 40.23 g = 152.71 g; 40% base 114.92 g + lid 41.50 g = 156.42 g.
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl MD5 e192d226eeb6866c1f3e4cfae4d0b3fe, 36.5972 cm3 (was 32.7728).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1_world.stl MD5 6826d9a9577d9f5b17c9b555e937e5cd, 36.5972 cm3 (was 32.7728).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl MD5 91d4e5af62f822bcd5f90f1858b20da0, 12.2242 cm3 (was 12.2242).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1_world.stl MD5 bf6e1a3c060b1869e9f131ef44f09480, 12.2242 cm3 (was 12.2242).
- _rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl MD5 2cd20af7b2226a75818fb1c3039a835e, 123.1184 cm3 (was 113.8908).
- _rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl MD5 86d7b9f253aba09d5c68ec594dda12e8, 44.8462 cm3 (was 44.8462).
- enclosure37_unified.py MD5 ff952d4b938cdcf8de561fb55f6194ad. _prototype_thin_abs/build_prototype_thin_abs.py MD5 d6cb84491a1c9b387a5a261ebb7e1f96. All six STLs watertight, consistent winding, single bodies.
- viewer_scene.json MD5 1f0dab1a13ad8fe980d6a19367a4ac2d. Pages page, page, page and dashboard page updated.
- Drawing: project files and PDF.
- Not sent to the print coordinator and not printed.

## Rev 3.8z4 (Dec 30 2026): power board rotated 180 degrees, perfboard mounts at 64 x 40.5 ()
Snapshot before this change: _archive/pre_ld139z4_power_flip_20261230.zip.
Additional snapshots: _archive/pre_ld139z4_perfboard_mounts_20261230.zip and _archive/pre_ld139z4_perfboard_40p5_correction_20261230.zip.
- Power board rotated 180 degrees in its own plane about its centre. MOSFET and heatsink now at top, X 134.0..157.5, Z 111.0..131.0. Capacitors at bottom; all four terminals along the right edge beside Partition B. 50 W resistor remains outside on the rear bar.
- Logic and Power perfboards remain centred. Both use the designer's corrected 64 x 40.5 hole spacing: insets 4.75 / 45.25 across the 50 mm width and 3.0 / 67.0 along the 70 mm length. This is symmetric under 180 degree rotation.
- Logic standoff X 69.75 / 110.25 (was 68.0 / 112.0); Power standoff X 126.75 / 167.25 (was 125.0 / 169.0); all at Z 70.5 / 134.5. Uno and lid mounts unchanged.
- All eight moved standoffs are dia 7.0, with dia 2.6 x 8.0 pilots, 0.4 entry chamfers and 2.2 radial wall. Thin prototype pilots remain dia 2.6 x 5.6 deep.
- Minimum standoff gaps: dividers 3.45; PWM pocket 13.9; lid bosses 2.37; divider cable slots 3.71; outer cable ports 10.22; extrusion mounting slots 7.71.
- PWM clearance to Power board: orientation A 13.33 to diode; reversed B 8.16 to diode. The previous reversed-PWM capacitor contact is resolved.
- Minimum air gap from power conductors to Logic: 7.57 (+12 V bus bolt to Pico USB); Power board diode to Logic PCB 11.28. Target 4.0 met.
- Heatsink gaps: top wall 14.2, lid 7.62, A-top lid boss 9.06, top cable slot 14.78. Capacitors to lid 3.6.
- Ports unchanged. Route 60 V supply from bottom power entry to upper-right terminal; route nozzle and workpiece pair from lower-right spark terminal down to the bottom. Gate and sense wires cross the Power bay toward Logic.
- Remaining overlaps inside the modelled boards: one Power film capacitor overlaps the gate and spark terminals. Mounting screws overlap that Power capacitor, the Power 60 V terminal and the Logic 12 V terminal. Logic 12 V and gate terminals also overlap parts of the Pico model.
- No overlap between Power board and enclosure, or between base and lid. Enclosure changes are local to the eight moved standoffs. Existing print orientations retained; downward overhang areas unchanged, no new supports. Merged USB/X opening unchanged.
- ABS mass: base solid volume 113.8908 cm3, only 0.0006 cm3 more than Rev 3.8z3; lid unchanged. Previous sliced estimate retained: 144.25 g at 30% infill and 147.84 g at 40%. Not resliced.
- _rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl MD5 66d44310fb872a3081cb6f44b06288a4, 113.8908 cm3 (was 113.8902).
- _rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl MD5 3a19d2a178c403049ecffdcba1e7530f, 44.8462 cm3 (unchanged).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl MD5 163e4cdd2e53920edabb46dd34aaa34e, 32.7728 cm3 (was 32.7726).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl MD5 91d4e5af62f822bcd5f90f1858b20da0, 12.2242 cm3 (unchanged).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1_world.stl MD5 6b7187a69bf89c3acedd304a96913a65, 32.7728 cm3 (was 32.7726).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1_world.stl MD5 29e30afaa04662fa4c6c7d25511e66bb, 12.2242 cm3 (unchanged).
- enclosure37_unified.py MD5 d94006286410fc38d6b59ba355c5ff91. _rev37_enclosure/detail/boards.py MD5 df2cc291e547870a9915af9e88176919. All six STLs watertight, consistent winding, single bodies.
- viewer_scene.json MD5 a7d3d25c459884063885e4b0708d4321, enclosure and board meshes updated. Pages page, page, page and dashboard page updated.
- Drawing: project files and PDF.
- Not sent to the print coordinator and not printed.

## Rev 3.8z3 (Dec 30 2026): zip ties removed, Partition A lowered for two-way PWM ()
Snapshot before this change: _archive/pre_ld139z3_pwm_20261230.zip (canonical sources, canonical and prototype STLs, MANIFEST.md, viewer_scene.json, and four page sources).
- All eight zip-tie posts and their slots removed, including the X stepper pair moved in Rev 3.8z2. Cable notches and lid pinch tabs retained as strain relief.
- PWM knob hole unchanged at X 106.5, Y 372.6. Partition A lowered from Y 369.4 to Y 363.1 for Z 99.74..145.2; full height elsewhere. Lid insulating divider, +12 V ring lugs and bus boss unchanged.
- PWM pocket X 88.0..125.0. Orientation A X 88.5..115.5; reversed B X 97.5..124.5. The combined pocket allows 0.5 nominal clearance around the outer ends in the two orientations; reversed board contact with the capacitor is noted below.
- Lid retaining tabs X 86.0..88.0, Z 116.0..130.0 and X 125.0..127.0, Z 134.0..143.5, starting Y 365.1.
- Divider clearance including 2.5 bottom solder protrusion: A 2.0 below solder; reversed B 2.5 below components.
- All four previous top-band lid bosses removed. Two lid screws at top and two at bottom, with matching lid holes.
- Lid screw centres (X, Z): A top (131.0, 143.2), offset 12.4 +X along the top wall to clear PWM and its right retaining tab; B top (175.6, 143.2), centred on B; A bottom (118.6, 74.0), offset inward along A to preserve the bottom power entry; B bottom (175.6, 66.8), centred on B.
- Lid screw spacing: top 44.6, bottom 57.0, A pair 70.28, B pair 76.4.
- All 16 base M3 pilots printed at dia 2.6 with 0.4 x 0.4 entry chamfers; screw directly into printed ABS, no post-drilling.
- 4 lid pilots dia 2.6 x 10.0 deep. 12 board pilots (4 Logic/Pico, 4 Power, 4 Uno/CNC Shield) dia 2.6 x 8.0 deep, leaving 1.2 at the rear. PWM retained by lid tabs in both orientations; no PWM screw holes.
- Bosses dia 7.0 around pilots, giving 2.2 radial wall. Both bottom lid bosses remain dia 6.0 below Y 369.9 to clear circuit boards, then taper at 45 degrees to dia 7.0.
- Lid: four dia 3.4 clearance holes and two dia 3.4 busbar clearance holes with dia 6.2 x 4.2 counterbores. Four extrusion mounting slots unchanged, 3.4 x 9.4.
- Thin prototype still omits lid bosses and holes. Its 12 board pilots are dia 2.6 x 5.6 deep to retain a 1.2 floor in its thinner back.
- Additional snapshots within Rev 3.8z3: _archive/pre_ld139z3_lid_t_mounts_20261230.zip and _archive/pre_ld139z3_m3_pilots_20261230.zip.
- Warning: reversed PWM board touches the modelled power capacitor at X 124.5. Reversed solder is 0.5 and reversed components 1.0 from that capacitor. Separate power-side conductors are at least 7.0 from Logic board components. Reversed terminals face the Logic board; connect both terminal blocks before installing.
- Merged USB/X stepper opening unchanged. Existing print orientations retained; no new supports. No new solid overlaps.
- Estimated ABS with four perimeters, gyroid, 8 mm brim, no supports: 30% infill base 104.02 g + lid 40.23 g = 144.25 g; 40% infill base 106.34 g + lid 41.50 g = 147.84 g.
- _rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl MD5 101af6a47d857e847cf8f85901bc38f3, 113.8902 cm3 (was 117.6734).
- _rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl MD5 3a19d2a178c403049ecffdcba1e7530f, 44.8462 cm3 (was 44.8881).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl MD5 fbcbe9ad5ad3e1ff7426a33af6cc973b, 32.7726 cm3 (was 35.3691).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl MD5 91d4e5af62f822bcd5f90f1858b20da0, 12.2242 cm3 (was 12.2463).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1_world.stl MD5 ae5f41cee2c81a743dd74293c87d05e0, 32.7726 cm3 (was 35.3691).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1_world.stl MD5 29e30afaa04662fa4c6c7d25511e66bb, 12.2242 cm3 (was 12.2463).
- enclosure37_unified.py MD5 2f87c72a2d00ccd2af83e13c6a0feb1f. All six STLs watertight, consistent winding, single bodies.
- viewer_scene.json MD5 75b945830737e8de6480cf2e96988b9e, enclosure and PWM meshes updated. Pages page, page, page and dashboard page updated.
- Drawing: project files and three-page PDF; page 2 shows lid mounts, page 3 lists screw holes.
- Not sent to the print coordinator and not printed.


## Rev 3.8z2 (Dec 30 2026): Pico micro-USB moved to the top wall ()
Snapshot before this change: _archive/pre_ld139z2_picousb_20261230.zip (canonical enclosure script, board model, scene script, prototype script, canonical and prototype base and lid STLs, MANIFEST.md, viewer_scene.json, and four page sources).
- Left wall restored to solid by removing the Rev 3.8y side notch; lid lip restored there.
- Pico orientation matches the designer's photo with the column-03 edge toward X 65. Connector centre remains X 80.5, Y 361.65. Connector corrected along Z to 127.4..133.0 (formerly 134.0..139.6); mouth is 4.5 inside the perfboard top edge, estimated from the photo.
- Top-wall USB notch X 74.5..86.5, floor Y 357.15, open to rim Y 381.4. A separate notch would overlap the X stepper slot X 64.5..75.5 by 1.0, so the openings are merged into one stepped opening X 64.5..86.5. X stepper cable position and floor Y 372.4 unchanged.
- X stepper lid pinch tab now X 64.8..74.2, only over the stepper-cable part. No pinch tab over USB; lid lip relieved across the whole opening.
- X stepper zip-tie post pair moved 2.3 toward -X: X 64.7..68.2 and 70.5..74.0, preserving all eight slots and clearing the USB plug.
- Lid screw moved from X 81.0 to X 124.0, Z 141.4, the nearest clear position on the top band. Four lid screws remain.
- USB plug 8.0 thick occupies 17.65..25.65 from the extrusion face, 3.65 beyond the 14.0 X-carriage zone. Nominal STL size and fastener pilots unchanged. Rev 3.8z print improvements retained.
- PWM controller unchanged. Required dual-orientation envelope at the current knob, X 88.0..125.0 and Y 365.1..380.1, crosses Partition A by 7.6. Proposal not applied: move knob 8.1 toward -X to X 98.4, adjust tabs, lid reliefs and +12 V busbar, and retain the X 124 lid screw.
- _rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl MD5 4445aaf61986d6595a919e90445086b0, 117.6734 cm3 (was 117.6485).
- _rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl MD5 5480d6b2f7167a9b64ea41ec48da8456, 44.8881 cm3 (was 44.8937).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl MD5 e64862f06903332859785c6098eb11bb, 35.3691 cm3 (was 35.3620).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl MD5 895e31973b15eac69ad5eea095c2dc95, 12.2463 cm3 (was 12.2490).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1_world.stl MD5 8253ea41cbb218f191d1a73bebd92f86, 35.3691 cm3 (was 35.3620).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1_world.stl MD5 59fa237815e055d235ad9e73342f3945, 12.2463 cm3 (was 12.2490).
- enclosure37_unified.py MD5 f4eafc06d1d77ae2acbb28245b48ed6b. All six STLs watertight, consistent winding, single bodies. No new overlaps.
- viewer_scene.json MD5 949545f9b12185f606087e53abb0a84c, enclosure and Pico component meshes updated. Pages page, page, page and dashboard page updated.
- Drawings: project files and project files with PDFs.
- Not sent to the print coordinator and not printed.

## Rev 3.8z (Dec 30 2026): ABS printing improvements and machine fit check ()
Snapshot before this change: _archive/pre_ld139z_printfit_20261230.zip (canonical enclosure script, prototype script, canonical and prototype base and lid STLs, MANIFEST.md, viewer_scene.json, and four page sources).
- Restored through slots in all eight zip-tie posts: hexagonal, 3.0 wide, 1.6 straight sides with 45 degree roof and floor, centred Y 362.8. Six posts have 1.3 on each side. The two Y posts have 1.2 on the Uno side and are backed by the right wall on the outer side.
- Left power-entry pinch tab tip moved from Y 371.4 to Y 372.2; gap above floor Y 369.4 increased from 2.0 to 2.8.
- R2 inside fillets between walls, at the back plate and along both dividers, interrupted at boards, standoffs, bosses, mounts and openings. R2 rounds on the four outer vertical corners of base and lid. 0.5 lead-in chamfer on the lid locating lip.
- PWM 7.2 hole changed to a teardrop pointing +Y, upward in print orientation. Shallow outer washer recess remains circular.
- STL geometry is nominal and not scaled for ABS shrinkage; compensate in the slicer. Fastener pilots unchanged; drill after printing. Pico USB opening unchanged pending the designer's clarification.
- ABS estimate with 4 perimeters, gyroid infill and 8 mm brim, no supports: 30% base 106.88 g + lid 40.30 g = 147.18 g; 40% base 109.30 g + lid 41.57 g = 150.87 g.
- _rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl MD5 cbc9116080ecf90eaa0b2a7f027e77ec, 117.6485 cm3 (was 116.2941).
- _rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl MD5 c15308d97d58113776240017cb2536c6, 44.8937 cm3 (was 44.9721).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl MD5 6958608e9f5dbe9fe166db4afe6b7a5f, 35.3620 cm3 (was 33.8639).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl MD5 7a9ce5dcb78b589978caca228538db28, 12.2490 cm3 (was 12.3061).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1_world.stl MD5 568ef0692ccdaf9cbcadd41e3a564a14, 35.3620 cm3 (was 33.8639).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1_world.stl MD5 dbf3867104e7ea358ceaeb6989ee5757, 12.2490 cm3 (was 12.3061).
- enclosure37_unified.py MD5 8af09d2918fe6d66779e9407aa75cf99. All six STLs watertight, consistent winding, single bodies. No new overlaps; pre-existing Pico USB and lid boss overlap remains.
- Fit (a), fits: mounting slots at X 85 and 215, 130.0 apart, matching measured centres; +/-3.0 adjustment per slot.
- Fit (b), fits with 1.0 vertical clearance near the extrusion: enclosure bottom 2.0 and top 88.0 above the T-plate; the designer measured 89.0 to the carriage obstruction. X carriage extends about 14.0 from the extrusion face Y 340. X stepper exit Y 372.4..375.8 = 32.4..35.8 from that face; spark/xhar exit Y 372.4..375.2 = 32.4..35.2. Both are at least 18.4 beyond the carriage zone across full X travel. Lid outer face is 44.2 from the extrusion. PWM shaft reaches 98.86 above the T-plate but starts 26.9 from the extrusion including its washer and nut.
- Fit (c), tight for side cables: body and lid are 180.0 wide; lid lip is internal. In 203.2 (8 in), total spare room is 23.2, or 11.6 per side when centred. Right Y exit is 32.4..35.8 from the extrusion face; left Pico opening starts 17.15 from it. Proposed routing only, not applied: turn side cables up, down or toward the lid and use a right-angle Pico USB plug.
- viewer_scene.json MD5 89ee3a48495a150793ceacf3795548c1, only r3_17a and r3_17b replaced. Pages page, page, page and dashboard page updated.
- Drawing: project files and .pdf.
- Not sent to the print coordinator and not printed.

## Rev 3.8y (Dec 30 2026): left-wall Pico micro-USB access restored for troubleshooting ()
Snapshot before this change: _archive/pre_ld139y_picousb_20261230.zip (canonical enclosure script, board model, prototype script, canonical and prototype base and lid STLs, MANIFEST.md, viewer_scene.json, and four page sources).
- Current modelled Pico connector: X 76.75..84.25, Y 360.3..363.0, Z 134.0..139.6; centre X 80.5, Y 361.65, Z 136.8. The modelled connector, and the connector in the designer's earlier photos, faces the top wall (+Z).
- Left-wall (-X) notch: centre Z 136.8, 12.0 wide, Z 130.8..142.8; floor Y 357.15, 4.5 below the connector centre, open through to the rim Y 381.4. Full through cut of the 2.8 wall. No lid pinch tab; lid lip relieved Z 130.3..143.3.
- xstep_L zip-tie post blocked part of the plug path and was moved 4.2 toward +X, from X 62.8..66.3 to X 67.0..70.5, same Z 138.2..141.7. Bosses, standoffs, left mount slots, divider slots and 60 V isolation unchanged.
- the designer reported that the plug starts around 11 mm left of the breadboard edge. Reading this as beyond the perfboard edge X 65.0 gives X 54.0: 8.8 beyond the inner face X 62.8 and 6.0 beyond the outer face X 60.0; 22.75 farther -X than the modelled connector's left edge. Board not moved. The 21.0 wide Pico PCB would not pass through the 12.0 notch in that interpretation. Confirm the measurement before printing.
- Modelled connector mouth is 8.4 from the top outer wall and 5.6 from its inner wall; the lid boss at X 81.0, Z 141.4 still overlaps it.
- _rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl MD5 18576fdd846e131026d39e6753785cce, 116.2941 cm3 (was 117.1089).
- _rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl MD5 5bb3b9c3ec7025326aae9dc2fa3e2861, 44.9721 cm3 (was 45.0217).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl MD5 1f2d3b6271f9a4f309c84f77f55a3e71, 33.8639 cm3 (was 34.0967).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl MD5 5691233622de238369fb3fbc57c40bdc, 12.3061 cm3 (was 12.3269).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1_world.stl MD5 b009e6512d13cc4d3bdb3a2db52df00e, 33.8639 cm3 (was 34.0967).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1_world.stl MD5 6650e27c26dd221368ff50e5c2dc411e, 12.3061 cm3 (was 12.3269).
- enclosure37_unified.py MD5 01ee91f152cea72bc85f6e6abcd6a7d1. Checks: all six STLs watertight, consistent winding, 1 body. No new overhangs or overlaps; the previously recorded overlaps remain.
- viewer_scene.json MD5 876efdf6f3ab50619703577b9e37ecff, only r3_17a and r3_17b replaced. Pages page, page, page and dashboard page updated.
- Drawing: project files and .pdf.
- Not sent to the print coordinator and not printed.

## Rev 3.8x (Dec 30 2026): Y stepper slot moved to the Y driver motor header and widened for limit switches ()
Snapshot before this change: _archive/pre_ld139_ystep_20261230.zip (canonical and prototype scripts, canonical and prototype base and lid STLs, MANIFEST.md, viewer_scene.json, and four page sources).
- the designer corrected the stepper cable locations: the cables plug into the 4-pin motor header beside each A4988 driver on the CNC Shield V3. The earlier position at Z 86.0 was based on the wrong pin location.
- Y motor header estimated at X 217.7, Z 121.8, on the shield top Y 363.4, with the flipped Uno and USB-B at -Z. Positions taken from scaled top views of the common CNC Shield V3 (https://github.com/Spraio/Fritzing-Parts and https://docs.keyestudio.com/projects/KS0160/en/latest/docs/KS0160.html), approximately +/- 1 mm relative to the Uno layout.
- Right-wall (+X) ystep slot moved 36.0 mm up, centre Z 86.0 to Z 122.0, and widened from 6.5 to 11.0 for the Y 4-core cable plus 2 future limit switch pairs (allowing three 22-24 AWG wires per switch). Slot Z 116.5..127.5, floor Y 372.4. Lid pinch tab Z 116.8..127.2, tip Y 375.8, pinch gap 3.4; matching lid lip relief. Old slot closed.
- Clearance: 10.9 mm to the right-side lid screw boss and 17.7 mm to the inside of the top wall. Board standoffs, busbar and Rev 3.8t divider slots unchanged. X stepper slot retained at X 70 as the designer confirmed. Existing Y zip-tie anchor posts remain at Z 77..81 and Z 91..95.
- A motor header is at the same Z 121.8, X 193.7. X and Z motor headers are about Z 100.5. Y and X limit switch pins are along the +Z end of the shield at about Z 133, X 209.7 and X 204.7; their wires can run to the new slot with a short diagonal route.
- _rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl MD5 0240c8e3bb43498c39371cc70c811fde, 117.1089 cm3 (was 117.2223).
- _rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl MD5 a82832001813ab756f340ef7b388a2fd, 45.0217 cm3 (was 44.9641).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl MD5 d7a47fff4b87f05596b31f36061d37dc, 34.0967 cm3 (was 34.1291).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl MD5 50cd580cd1e26009efd05c6a27d788a0, 12.3269 cm3 (was 12.2989).
- _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1_world.stl MD5 3d7298f4ae713a0b83e5c557bd749567, 34.0967 cm3 (was 34.1291).
- _prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1_world.stl MD5 a1006b35d74f59cc771d10807ec20658, 12.3269 cm3 (was 12.2989).
- enclosure37_unified.py MD5 09805f4a5ca3baf3d3a8ee22f64af340. Checks: all six STLs watertight, consistent winding, 1 body. No new overhangs or overlaps; the previously recorded overlaps remain.
- viewer_scene.json MD5 3682894c3a4388a857b5326026e62025, only r3_17a and r3_17b replaced. Pages page, page, page and dashboard page updated.
- Drawing: project files and .pdf.
- Not sent to the print coordinator and not printed.

## Rev 3.8w (Dec 30 2026): r3_09 larger R 13.4 corner fillet, r3_08c solid rounded cheek with F4 adjustment slot, for review ()
Snapshots before this change: _archive/pre_ld137w_r3_09_larger_blend_20261230.zip (MD5 1702e10fe50b183de939b911e68a6d14), taken before any Rev 3.8w change; _archive/pre_ld137w_r3_08c_slotted_cheek_20261230.zip (MD5 e3dd83dce4394ba961babab89cc908d5), supplemental snapshot taken after the r3_09 change and before the r3_08c change.
- r3_09: the designer noted there was more room at the rear-pulley channel corner. The earlier clearance calculation that set the R 2.0 limit was wrong: the existing R 2.0 fillet was actually 4.80 mm from the pulley flanges. New concave circular R 13.4 fillet at floor Z 4.0 / rear wall Y 283.0, X 144.7..160.0, centered at Y 269.6, Z 17.4. It runs from (Y 269.6, Z 4.0) to (Y 283.0, Z 17.4). Added 539.74 mm3, removed nothing.
- Limiting feature: the R 11 rear pulley flanges, X 146.5..149.0 and X 151.0..153.5. Closest point on the fillet Y 281.28, Z 10.83; on the pulley Y 280.79, Z 11.11. Minimum clearance 0.564 mm, also against the full OD envelope. At X 150 the V-groove root is R 10, which is why that section showed more room. Maximum circular radius for 0.5 mm clearance is about R 13.57. Fillet to return wire 1.248 mm, to tank 3.425 mm. Existing whole-part minimum gaps unchanged: tank 0.925 mm, tank rim 0.300 mm. Captive-nut slots and the 45 deg taper unchanged.
- r3_09_lower_underpass_arm_x1.stl MD5 408fb5d5db2da6be0ac43afee4a94cb1 (was 42cb34d5a14f30c12ffd1992ddcacea2), 36.789 cm3 (was 36.249). Watertight, consistent winding, 1 body, no overhangs needing support in xface.
- r3_08c: the designer rejected the sharp notch and pocket in Rev 3.8v and drew a solid cheek outline. New solid slab X 138.0..147.6 (9.6 mm thick). Tangent S blend starts at the front of the F3 ear (Y 168.0, Z 175.0) and reaches the straight front edge Y 161.40 at Z 162.0; straight down to Z 142.0, R 4 corner into horizontal bottom Z 138.0, back to the column with a concave R 2 fillet following the curved column. Pocket filled. F3 axle bore preserved.
- Deviation from markup: a front edge at Y 168 cannot hold the requested slot. With Y 168, the slot at the nominal Y 170.40 would leave only 0.70 mm of wall, and Y 166.15 would break through the front. Front edge moved forward 6.60 mm to Y 161.40.
- F4 slot: 3.4 mm wide, Z 145.0, rounded ends. Axle center range Y 166.15..174.00 (7.85 mm travel); slot cut extents Y 164.45..175.70. Minimum wall around slot 3.05 mm. Nozzle entry angle: 1.50 deg at Y 166.15, 8.01 deg at nominal Y 170.40, 13.45 deg at Y 174.00. Rear end is limited by wire clearance to the column (1.103 mm). At the rear end, pulley to column is 1.50 mm, bolt 5.00 mm and nut 4.08 mm.
- Checked 18 slot positions and travel at both ends and nominal: only intended wire contacts overlap. Supply wire minimum clearance to the holder 1.103 mm across the range. Pulley to cheek axial gap 0.40 mm remains the existing arrangement, same as F3. Add one M3 flat washer (3.2 mm ID, 7 mm OD, 0.5 mm thick) under the F4 bolt head; both cheek faces are flat.
- r3_08c_upper_nozzle_holder_x1.stl MD5 37f8805b21e0a2def835628d3a6cb194 (was 2d64b3d02f3f61dfb08f3db0d1fd7ca7), 28.008 cm3 (was 26.481). Print extents 46.1 x 90.0 x 24.0 (xface). Watertight, consistent winding, 1 body, no overhangs needing support.
- r3_09b, r3_09d and r3_09e STLs were not regenerated this run and are byte-identical to their pre-run hashes. The pre_ld137v archive does not contain these STLs. The current r3_09b, r3_09d and the first five r3_09e spacers are byte-identical to older copies elsewhere on the box; the remaining seven spacers have no earlier byte copy for comparison.
- build_rev3.py MD5 d2a3e6d5d45acb7e19f2d9a9e6138c3d; scene_rev3.py MD5 de4d66ed0ede17ed14b8a15feb2bcbc8.
- Viewers: viewer_scene.json MD5 351dc1de61f4d90f873376aa265800c7; offline wire_edm_rev35_x_gantry_viewer.html MD5 c6762205587a3cd8f2dc8ff6593a67cb. Only p08c and p09 meshes replaced. Pages page, page, 61041f33 and dashboard page updated.
- Drawings: project files r3_08c_F4_rev38w_side_before_after.png, r3_08c_F4_rev38w_iso.png.
- Not sent to the print coordinator and not printed.

## Rev 3.8v (Dec 30 2026): r3_08c F4 moved toward the column for an 8.0 deg nozzle entry, rounded cheek bottom, r3_09 stem rib ledge taper, for review ()
Snapshot before this change: _archive/pre_ld137v_f4_aggressive_20261230.zip (build_rev3.py, scene_rev3.py, takeup34.py, r3_lib.py, MANIFEST.md, r3_08c and r3_09 STLs, viewer_scene.json, offline X-Gantry viewer), MD5 186dddda0133e7373769ac1dba4c1446.
- the designer tested Rev 3.8u and found the 1.50 deg entry not aggressive enough. He asked to move the idler toward the column so the wire wraps the column side of F4, and to round the cheek bottom like the F3 ear.
- r3_08c: F4 axle moved from Y 166.15 to Y 170.40, Z 145.0 unchanged. Same 623 V-groove pulley, M3x16 cantilever axle and M3 nut as F3. Cheek now spans Y 163.40..190.0.
- Wire path: leaves F3 front (Y 170.08, Z 174.09), reaches the column side of F4 (Y 175.32, Z 145.91), leaves at Y 175.36, Z 145.61, and enters the nozzle top (Y 170, Z 107.5) at 8.01 deg from vertical, leaning toward the front as it descends. Contact arc on F4 is 3.47 deg; the wire direction changes by 18.5 deg at F4 (incoming +10.5 deg, outgoing -8.0 deg). Bend at the nozzle entry lip 8.0 deg. Nozzle unmoved.
- Cheek bottom: R 7.0 ear carried around the bottom and up the rear side to Z 152, then a concave R 4.1 blend tangent to the ear rear (Y 177.4) ending on the column front face Y 181.5 at Z 156.1. No square bottom corner.
- Clearances: F4 pulley rear Y 175.4 to column front Y 180.5 is 5.1 mm; nut rear Y 173.0, gap 7.5 mm; pulley to cheek axial gap 0.4 mm, same as F3. Supply wire to p08c 1.40 mm, cut wire to p08c 2.60 mm.
- r3_08c_upper_nozzle_holder_x1.stl MD5 2d64b3d02f3f61dfb08f3db0d1fd7ca7 (was 8371e7c95489b70ec01bf6c2ae0ab0fd), 26.481 cm3 (was 28.943). Print extents 44.1 x 90.0 x 24.0 (xface). Watertight, consistent winding, 1 body, no overhangs needing support.
- r3_09: the designer asked for a taper at the square ledge under the right stem rib (underside Z 28.0, X 151..160, from the rib front back to the rear wall Y 283.0). Replaced by a 45 deg taper (from vertical) from (Y 283.0, Z 28.0) up and forward to (Y 279.0, Z 32.0), cut across X 150.9..160.1. Removed 51.09 mm3. Minimum distance from the taper to the rear pulley OD 3.26 mm. R 2.0 bottom corner fillet unchanged. Captive-nut slot region unchanged.
- r3_09_lower_underpass_arm_x1.stl MD5 42cb34d5a14f30c12ffd1992ddcacea2 (was b485195c7ac6025a3696e8be4e8f3dff), 36.249 cm3 (was 36.301). Watertight, consistent winding, 1 body, no overhangs needing support. p09 to rear pulley 0.80, to return wire 0.85, to tank 0.93, to tank rim 0.30.
- build_rev3.py MD5 78b43182d7d1582f38486c12ffc66bbd; scene_rev3.py MD5 76eee761bb5c74531c3862d4dd0aa2b7.
- No new overlaps. Travel check over X -70..70 and table Y -53.75..53.75 for p08c, p09, pul_F4, bolt_F4, nut_F4 found only the intended wire contact on F4 (1.31 mm3).
- Viewers: viewer_scene.json MD5 38077d196acb36ab7cfab0b708d67ac4; offline wire_edm_rev35_x_gantry_viewer.html MD5 5347710004921b03a49f25e35c1554c4. Only p08c, p09, F4 pulley, bolt, nut and the wire meshes replaced. Pages page, page, 61041f33 and dashboard page updated.
- Drawings: project files wire_path_F4_rev38v_before_after.png, r3_09_taper_rev38v_before_after.png.
- Not sent to the print coordinator and not printed.

## Rev 3.8u (Dec 30 2026): r3_08c second upper pulley F4 for nozzle contact, r3_09 rear-pulley corner fillet, for review ()
Snapshot before this change: _archive/pre_ld137_nozzle_contact_20261230.zip (build_rev3.py, scene_rev3.py, takeup34.py, r3_lib.py, MANIFEST.md, r3_08c and r3_09 STLs, viewer_scene.json, offline X-Gantry viewer), MD5 e8b165d919635d06747ff10106b5a1af. Taken before Rev 3.8t; it was only a backup, nothing was restored from it.
- Problem: the brass wire only touched the MK8 nozzle when pushed sideways, because the bore is wider than the wire. the designer asked for a second bearing above the nozzle so the wire snakes between two bearings and enters the nozzle at a slight angle, without moving the nozzle.
- r3_08c: left cheek (X 138.0..147.6, same as the F3 cheek) extended down and forward: Y 159.15..190.0, Z 138.0..170.0, with an R 7.0 ear around the F4 axle. F4 axle at Y 166.15, Z 145.0, dia 3.4 bore along X. Same 623 V-groove pulley (dia 10, 4 mm wide), M3x16 cantilever axle bolt and M3 nut as F3; pulley to cheek gap 0.4 mm. Threading is from the open +X side, as for F3.
- Wire path: leaves the front of F3 (Y 170.00, Z 174.81), internal tangent to the rear of F4 (arrives Y 171.15, Z 145.19), wraps about 11.3 deg on the rear of F4, leaves at Y 171.01, Z 146.17, and reaches the nozzle top (Y 170, Z 107.5) at 1.50 deg from vertical, leaning toward the front as it descends. Lateral shift inside the bore = (bore - wire) / 2: 0.075 mm for 0.25 mm wire, 0.100 mm for 0.20 mm wire, assuming the 0.4 mm MK8 orifice. Nozzle unmoved, cutting wire below stays vertical.
- r3_08c_upper_nozzle_holder_x1.stl MD5 8371e7c95489b70ec01bf6c2ae0ab0fd (was 6781e4deb842769cdb4b77ef5716712f), 28.943 cm3 (was 21.972). Print extents 48.35 x 90.0 x 24.0 (xface). Watertight, consistent winding, 1 body, no overhangs needing support.
- r3_09: concave R 2.0 fillet added in the rear-pulley channel corner where the channel floor (Z 4.0) meets the stem front face (Y 283.0), across X 144.7..157.0. Gap to the rear pulley OD 1.36 mm, to the return wire 2.24 mm. R 2.6 would touch the pulley. Added 10.57 mm3; captive-nut slots unchanged.
- r3_09_lower_underpass_arm_x1.stl MD5 b485195c7ac6025a3696e8be4e8f3dff (was b9bf01ba3f9d811288c3e7df583e4829), 36.301 cm3 (was 36.29). Watertight, consistent winding, 1 body, no overhangs needing support.
- build_rev3.py MD5 16d0c27d669aa254d0afba53c0f2ea02; scene_rev3.py MD5 6d13a84a3e6f0a8284d89f83e9c054b6 (wire path rerouted through F4, scene items pul_F4, bolt_F4, nut_F4 added).
- Clearances: pul_F4 to p08c 0.40, supply wire to p08c 1.40, cut wire to p08c 2.60, pul_F4 to p08d 40.3, pul_F4 to the black nozzle lead 8.6, pul_F4 to pul_F3 21.3. p09 to rear pulley 0.80, to return wire 0.85, to tank 0.93, to tank rim 0.30. No new overlaps; travel check over X -70..70 and Y table -53.75..53.75 found none.
- Viewers: viewer_scene.json MD5 46cacf9e992e039b11eded8769037f82 and offline wire_edm_rev35_x_gantry_viewer.html MD5 9fb8c67259e0260b090a20e8bab7da52; only p08c, p09 and the two wire meshes replaced, F4 pulley, bolt and nut appended. Pages page, page, 61041f33 and dashboard page updated. Wire Management page shows electrical leads only and was not changed.
- Drawings: project files wire_path_F3_F4_nozzle_rev38u.png, r3_09_rear_corner_rev38u_before_after.png.
- Hardware: 1 more 623 V-groove pulley, 1 M3x16 bolt, 1 M3 nut.
- Not sent to the print coordinator and not printed.

## Rev 3.8t (Dec 30 2026): r3_17a wire-routing slots in both bay dividers, for review ()
Snapshot before this change: _archive/pre_ld138_divider_grooves_20261230.zip (canonical and prototype scripts, canonical base and lid, four prototype STLs, MANIFEST.md, viewer_scene.json, offline X-Gantry viewer, and four page sources).
- the designer requested grooves cut all the way to the back plate so wires can run behind the boards. DIVIDER_SLOTS in enclosure37_unified.py: slots open at the lid-side edge Y 369.4 and cut down to the back plate floor Y 343.2. Back plate itself is uncut.
- Divider A (Logic / Power, X 117.4..119.8), 5 slots: Z 88.0 (w 3.5), Z 99.0 (w 3.0), Z 110.5 (w 4.0), Z 129.5 (w 3.5), Z 139.0 (w 4.0). Solid lengths from -Z wall to +Z wall, including both ends: 21.45 / 7.75 / 8.00 / 15.25 / 5.75 / 4.20 mm.
- Divider B (Power / Uno, X 174.4..176.8), 6 slots: Z 76.0 (w 3.5), Z 90.0 (w 3.0), Z 100.0 (w 4.0), Z 110.0 (w 3.5), Z 120.0 (w 4.0), Z 129.5 (w 3.0). Solid lengths from -Z wall to +Z wall, including both ends: 9.45 / 10.75 / 6.50 / 6.25 / 6.25 / 6.00 / 14.20 mm.
- Widths are minimum clear widths: 3.0 for 22-26 AWG, 3.5 for 18 AWG, 4.0 for twisted pairs; wires can also stack through the 26.2 mm depth. Side entries R 0.6 on both faces and R 0.8 at the lid-side edge. At the divider faces the posts are up to 1.2 mm narrower.
- Isolation: divider A remains solid opposite the 60 V input terminal (Z 72.0..84.16) and spark output terminal (Z 114.0..126.16), and at the bottom power entry that separates 12 V and 60 V. Divider B slots are offset from the SR5200 diode, standoffs and the lid screw boss. A retains 77.6% and B 73.9% of its length. Route 60 V and signal wires through separate slots.
- _rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl MD5 3e575bf48b0af68901a4b121702ba274 (was f2d08556ab983144ae9c81e57ff5630f), 117.222 cm3 (was 119.797; removed 2.575 cm3). enclosure37_unified.py MD5 e2af1277f9ce0cb9ac11b5eda7f508d4. Lid r3_17b unchanged, MD5 ae2734068c303e188763c17aaf305ff3; gap between divider top and lid lip remains 10.0 mm.
- Thin ABS prototype base regenerated from the canonical script, with R 0.25 entries added after thinning to retain rounded entries on the 0.8 mm dividers: _prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl MD5 c82ee459c13e3812c23da1e078e1a0ac, world copy MD5 a772330fd2be6fcf40254877126deafe, 34.129 cm3 (was 34.973; 2.41% less). Prototype lid unchanged. Not sliced.
- Checks: canonical and prototype bases watertight, consistent winding, 1 body. Only divider material removed. No additional downward-facing area in print orientation. Zero overlap with boards, PWM, busbar hardware and lid. Unchanged pre-existing overlaps remain between the Logic Pico USB and the base (10.72 mm3), and between the prototype and frame bolts (59.28 mm3, due to the prototype offset back plate).
- Viewers: viewer_scene.json MD5 af132c963e5ad2540a0037fe1fe80440, only r3_17a replaced. Offline wire_edm_rev35_x_gantry_viewer.html does not contain the enclosure and is unchanged (MD5 29ff377aadd371e6db97a6c8bc009f21). Pages page, page, page and dashboard page updated.
- Drawing: project files and .pdf (shaded with edges, dimensioned elevations of both dividers).
- Not sent to the print coordinator and not printed.

## Rev 3.8s (Dec 28 2026): r3_10 direct-drive take-up bracket shaft bore opened to dia 20.0 ()
Snapshot before this change: `_archive/pre_ld136_r3_10_bore20_20261228.zip` (build_rev3.py, r3_10 STL, MANIFEST.md, viewer_scene.json).
- the designer approved opening the shaft bore so the 18 mm r3_10d take-up spool can slide straight through the bracket without removing the spool from the motor shaft.
- Shaft bore opened from dia 18.0 to dia 20.0 (`TK_BORE_38S`, `tear_x(TK_BORE_38S, ..., ay=-1.0, az=0.0)`). Teardrop still points -Y (print up in yrear); apex at Y 253.06.
- `r3_10_worm_takeup_bracket_x1.stl` MD5 `59060fa68b13e97e64e7ddc26da6fb56` (was `6a268b2810edc2304e811fdd57d1a9d7`). Canonical yrear orientation, bounds 44.0 x 69.5 x 46.0 unchanged. Watertight, consistent winding, 1 body. Volume 17.135 cm3 (was 17.492), 17.8 g solid ABS at 1.04 g/cm3. Only material removed: 0.357 cm3 around the bore.
- Walls from the bore outline: 7.06 mm from the teardrop apex to the front edge (Y 246); 3.48 mm to the nearest dia 8.4 counterbores (the two lower M4 at Y 253.2 / 281.2, Z 125.0), 5.28 mm to those M4 holes themselves. The earlier 3.6 mm estimate was circle to circle; the teardrop lobes of the bore and counterbores reduce it to 3.48 mm, still a sound wall for ABS.
- Spool pass-through: r3_10d max radius about the shaft axis 9.0 mm (18 mm flanges). Nominal radial clearance 1.0 mm; about 0.93 mm after 0.7% ABS shrinkage of the bore. Sliding the spool along X from -40 to +40 mm gives zero overlap with r3_10.
- Clearances: zero overlap with all 214 other scene items, including r3_08, r3_09, r3_08d, r3_08c, r3_08f, r3_09b, r3_10d spool, motor, shaft and wires, and with the modeled M3x12 and M4x8 bolt envelopes. r3_08 and the motor touch at their mating faces as before. r3_09 gap 0.4 mm.
- Kept from Rev 3.8r: M4 holes dia 4.8, M3 holes dia 3.6, rear-web tie-bolt notches filled, M4x8 button head recommended.
- Viewers: `viewer_scene.json` MD5 `9c77dde2cd0aba6dfb0b3627f97b86eb`, only p10 replaced. Offline `wire_edm_rev35_x_gantry_viewer.html` MD5 `29ff377aadd371e6db97a6c8bc009f21`, p10 mesh, label and part notes updated. Master assembly page page (p10 mesh only) and X-Gantry page page (p10 mesh, label and notes) updated. Dashboard page updated.
- Drawing: `project files (shaded with edges).
- Not sent to the print coordinator and not printed.

## Rev 3.8r (Dec 28 2026): r3_10 direct-drive take-up bracket updated for ABS printing ()
Snapshot before this change: `_archive/pre_ld136_r3_10_abs_20261228.zip` (build_rev3.py, r3_10 STL, MANIFEST.md, viewer_scene.json, X-Gantry viewer HTML, scene_rev3.py, takeup34.py, r3_lib.py, and the master, X-Gantry and dashboard page sources).
- the designer approved the ABS red-team changes and measured the gearbox tapped holes at 7.0 mm deep.
- 4 x M4 gearbox clearance holes opened from dia 4.3 to dia 4.8 (`TK_M4_BORE_38R`). Teardrops still point -Y (print up in yrear). Counterbores unchanged, dia 8.4 x 2.5 deep from the +X face (X 137.1 to 139.6).
- 3 x M3 carriage mounting holes at (133, 182), (167, 182), (167, 144) opened from dia 3.3 to dia 3.6 (`TK_M3_BORE_38R`). Captive nuts stay in r3_08.
- The two leftover 6.5 x 6.5 cradle tie-bolt notches in the 5.0 mm rear web (X 139.8..146.3 and 153.7..160.2, Z 167.6..174.1, with 45 deg roofs) are filled.
- `r3_10_worm_takeup_bracket_x1.stl` MD5 `6a268b2810edc2304e811fdd57d1a9d7` (was `8b245412842d7638d147e9a090349456`). Canonical yrear orientation, bounds 44.0 x 69.5 x 46.0 unchanged. Watertight, consistent winding, 1 body. Volume 17.492 cm3 (was 17.184), 18.2 g solid ABS at 1.04 g/cm3.
- M4 stack-up: plate X 134.0..139.6 (5.6 mm). The button head seats on the counterbore floor at X 137.1, and the gearbox face is at X 134.0, so the screw passes through 3.1 mm (not the 5.1 mm reported in the red-team). With 7.0 mm deep gearbox holes: M4x8 engages 4.9 mm with 2.1 mm to the bottom; M4x10 engages 6.9 mm with only 0.1 mm to the bottom; M4x12 would bottom out by 1.9 mm. Recommended: M4x8 button head.
- Clearances: zero overlap with r3_08, r3_09, r3_08d, r3_08c, r3_08f, r3_09b, r3_10d spool, motor, shaft, wires, and modeled M3x12 and M4 bolt envelopes. r3_08 and the motor touch at their mating faces as before. r3_09 gap 0.4 mm, spool gap 1.0 mm.
- Viewers: `viewer_scene.json` MD5 `b24edc98e9f984e65acb50182cc349b6`, only p10 replaced (a full export reordered p18 and re-tessellated a few unrelated items, so it was not used). Offline `wire_edm_rev35_x_gantry_viewer.html` MD5 `075d0c5688f64657466097b791f1c29d`, p10 mesh, label and part notes updated. Master assembly page page and X-Gantry page page updated (p10 only; X-Gantry notes updated). Dashboard page updated.
- Drawing: `project files (shaded with edges).
- Not sent to the print coordinator and not printed.

## Prototype (Dec 28 2026): thin ABS concept enclosure, separate from Rev 3.8q ()
Separate prototype for a print-time estimate. The canonical Rev 3.8q enclosure is unchanged: `enclosure37_unified.py` MD5 `12f4fc7d3fb9548cd4a5f2123887f0d3`, `_rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl` MD5 `f2d08556ab983144ae9c81e57ff5630f`, `_rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl` MD5 `ae2734068c303e188763c17aaf305ff3`. Pages and viewers not changed. Manifest before this entry: `_prototype_thin_abs/_bk_MANIFEST.md.pre_prototype_thin_abs`.
- Folder: `_prototype_thin_abs/`. Built by `build_prototype_thin_abs.py` from the Rev 3.8q solids (enclosure37_unified.build_base / build_lid) by boolean thinning, so every interior feature stays where it was.
- Walls, back plate, both bay partitions, lid plate, lid lip, PWM anti-rotation tabs and lid insulating divider thinned to 0.8 mm (one 0.8 mm extrusion line). Outer faces moved inward: X 60..240 -> 62.0..238.0, Z 62..148 -> 64.0..146.0, back face Y 340 -> 342.4, lid outer face Y 384.2 -> 382.2. Interior unchanged: X 62.8..237.2, Z 64.8..145.2, floor Y 343.2, rim Y 381.4.
- Partitions kept centred: A X 118.2..119.0, B X 175.2..176.0. Lid lip 0.8 thick (outer locating faces kept, 0.3 from the cavity walls), 2.0 deep. PWM tabs 0.8 thick, faces toward the board kept (0.4 clearance): X 85.3..86.1 and 114.9..115.7. Lid divider 0.8, Z 103.1..103.9.
- Removed: 4 lid screw bosses in the base and 4 lid screw holes in the lid (lid held with tape or zip ties). Lid lip reliefs at the old screw bosses remain as small gaps in the lip.
- Busbar studs on the lid: inward dia 12 bosses and counterbores removed; plain dia 3.3 holes at X 74, Z 83 and Z 124. Bolt heads sit on the outer face.
- PWM knob: washer recess removed with the outer wall; dia 7.2 hole kept at X 106.5, Y 372.6. Thread runs from the shoulder Z 144.8 to Z 149.8: 3.8 mm past the 0.8 wall, about 1.4 mm past the washer + nut (2.4 together). The earlier estimate of about 1.8 mm assumed the shoulder sits at the inner wall face; it sits 0.4 mm below it.
- Extra material kept only at the frame bolts and board standoffs: 4 inside pads 16.0 x 10.0 x 2.4 mm on the back plate around the mount slots (local thickness 3.2). Pads are inside so the back face stays flat on the bed. Board standoffs unchanged (dia 6, top Y 349.2, dia 2.75 pilots).
- Consequence: the back face is at Y 342.4 instead of Y 340, so bolted to the frame the base sits 2.4 mm off the rear column faces.
- Kept in place: all 12 board standoffs, 4 mount slots, cable notches (X stepper + take-up, X harness, power entry, USB-B, Y stepper), zip-tie posts, lid vents, pinch tabs, PWM position.
- Print-oriented STLs: `_prototype_thin_abs/prototype_thin_abs_enclosure_base_x1.stl` (back plate on bed, 176.0 x 82.0 x 39.0) MD5 `b0b411aadc02e87a39524b9b6f369cb1`; `_prototype_thin_abs/prototype_thin_abs_enclosure_lid_x1.stl` (outer face on bed, 176.0 x 82.0 x 16.2) MD5 `db12b7c782188906101899c3bddc88da`. World-frame copies: `prototype_thin_abs_enclosure_base_x1_world.stl` MD5 `3012b7d4edf6faf6a4687477060c46c3`, `prototype_thin_abs_enclosure_lid_x1_world.stl` MD5 `0d5a09eab9747d03ee4a00b65bc322c6`.
- Checks: all four STLs watertight, consistent winding, 1 body, 1 connected piece. Volumes: base 34.973 cm3 (36.4 g solid ABS at 1.04 g/cm3), lid 12.299 cm3 (12.8 g), total 47.272 cm3 = 49.2 g (Rev 3.8q solid 119.80 + 44.96 cm3 = 171.4 g). Lid/base overlap 0. PWM board, components, yellow component, shaft and nut overlap 0 with base and lid. No interior material lost beyond the intended thinning and boss removal.
- Drawing: `_prototype_thin_abs/prototype_thin_abs_enclosure_drawing.png` and `.pdf` (shaded with edges, `render_panels.py` + `compose_drawing.py`).
- Print status: the designer approved printing only the thin ABS prototype lid. the print coordinator started it at 2:17 AM ET Dec 28, 2026; estimated 1 h 4 min, 14.4 g ABS. Gcode `project files Prototype base and full-thickness enclosure not printed.

## Rev 3.8q (Dec 28 2026): PWM controller wholly inside the Logic bay, partition A restored, potentiometer offset to the +X board edge ( fix)
Snapshot before this change: `_archive/pre_ld132_pwm_partition_fix_20261227_2359.zip` (enclosure37_unified.py, scene_rev3.py, MANIFEST.md, viewer_scene.json, r3_17a, r3_17b, X-Gantry viewer, and the Rev 3.8p page sources).
- Rev 3.8p problem: the PWM board spanned X 93.5 to 121.5 and crossed partition A; the base had partition A cut away from Y 363.8 to the rim over Z 99.2 to 145.2. Also the potentiometer was modeled at the centre of the board width, but the designer's photo shows it about 8 mm from one edge of the ~28 mm wide board; with the pot pointing +Z and components facing the lid (+Y), that edge is the +X edge.
- Partition A (X 117.4..119.8) restored completely, solid up to its top Y 369.4 over its full length.
- Logic-bay top lid screw and its dia 6.0 boss moved from X 90 to X 81, Z 141.4 (boss X 78.0..84.0; 2.5 mm to the cable slot end X 75.5, about 0.8 mm to the xstep_R zip-tie post ending X 77.2). Matching lid hole and lip relief moved with it. Other three lid screws unchanged (X 147, 180.6, 234.2).
- PWM board X 86.5..114.5 (was 93.5..121.5), wholly inside the Logic bay (X 62.8..117.4). Pot axis X 106.5, Y 372.6, 8.0 mm from the +X board edge. Board +X edge 2.9 mm from partition A. Board -X edge 2.5 mm from the moved boss. Y 364.6..380.6 and Z unchanged (PCB Z 114.8..144.8, yellow component down to Z 100.24).
- Lid anti-rotation tabs moved with the board: X 84.1..86.1 and X 114.9..116.9, Z 124..136, Y 366.0..381.4, 0.4 mm to the board; right tab 0.5 mm from partition A.
- Lid insulating divider shortened from X 65.6..92.3 to X 65.6..85.3, 1.2 mm before the board. Lid lip relief near the top wall now X 85.5..115.5.
- Kept from Rev 3.8p: internal PWM, dia 7.2 hole, dia 12.4 washer recess for the 11.4 mm washer leaving 2.0 mm wall, pot bushing dia 6.8, 5 mm thread, nut + washer 2.4, busbar studs at X 74, 11.0 mm top-wall cable slot (X 64.5..75.5) for the X stepper cable and take-up gearmotor wires, external r3_17c housing removed.
- Files: `_rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl` MD5 `f2d08556ab983144ae9c81e57ff5630f`, watertight, 1 body, 119.80 cm3. `_rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl` MD5 `ae2734068c303e188763c17aaf305ff3`, watertight, 1 body, 44.96 cm3. `enclosure37_unified.py` MD5 `12f4fc7d3fb9548cd4a5f2123887f0d3`.
- Checks: no overlap of PWM board, components, yellow component, shaft or nut with base, lid, Logic board parts or busbar hardware; base and lid do not overlap. Clearances: shaft to hole 0.19 mm radial; board to lid tabs 0.4 mm; components to lid 0.8 mm; board to moved boss 2.54 mm; +12V ring lugs to PWM components 4.7 mm; divider to yellow component 3.2 mm; Pico USB to board 3.8 mm.
- Insertion: with the lid off, lower the controller about 15 mm so the shaft clears the top wall, slide it in from the open front (checked at 15, 16 and 18 mm down, no collision), then lift it straight up so the bushing enters the hole (lift checked every 0.5 mm, no collision). Closing the lid onto the seated controller has no collision.
- Viewers: `viewer_scene.json` updated (only r3_17a, r3_17b and the five PWM items changed; all other items identical to the snapshot). Master assembly page page, enclosure page page, wire management page page and dashboard page updated. Offline X-Gantry viewer does not show the enclosure, unchanged.
- Drawing: `project files and `.pdf` (copy in rev3/).
- Not sent to print.

## Rev 3.8p (Dec 27 2026): PWM controller moved inside the Logic bay, busbar studs moved, X stepper slot widened ()
Snapshot before this change: `_archive/pre_ld132_pwm_inside_20261227_2341.zip`. Previous base and lid also kept as `_archive/r3_17a_unified_enclosure_base_x1_rev38o_pre_pwm_inside.stl` and `_archive/r3_17b_unified_enclosure_lid_x1_rev38o_pre_pwm_inside.stl`. External housing archived as `_archive/r3_17c_pwm_housing_x1_rev38n_external_ld132.stl`.
- the designer's measurements: PWM 16 mm thick; Logic board components rise about 5 mm from the breadboard; potentiometer dia 6.8 with only 5 mm of thread; nut + washer 2.4 mm; washer dia 11.4.
- PWM controller inside the Logic bay, flat and parallel to the Logic board, near the lid, component side toward the lid (+Y) so the terminal screws are reachable with the lid off. Potentiometer points +Z through the top wall of the base.
- Pot axis X 107.5, Y 372.6. X 107.5 instead of about X 100: the lid screw boss at X 90, Z 141.4 (dia 6) reaches the rim and would hit the 28 mm wide board if the pot were at X 100.
- Board X 93.5..121.5 (0.5 mm from the boss, which ends at X 93.0), Y 364.6..380.6 (0.8 mm to the lid inner face Y 381.4), PCB Z 114.8..144.8, yellow component on the lower edge down to Z 100.24. Board 30 x 28 is a photo-scaled estimate.
- Top wall: dia 7.2 hole at X 107.5, Y 372.6; dia 12.4 washer recess on the outside, 0.8 deep (floor Z 147.2), leaving 2.0 mm of wall. Thread 5.0 from the shoulder at Z 144.8 reaches Z 149.8; washer + nut 2.4 leave about 0.6 mm of thread. Recess edge Y 378.8 leaves a 2.6 mm rim to the base rim Y 381.4.
- Anti-rotation: two tabs on the lid inner face beside the PCB side edges, X 91.1..93.1 and X 121.9..123.9, Z 124..136, Y 366.0..381.4, 0.4 mm clearance to the board.
- Partition A (X 117.4..119.8, top Y 369.4) relieved locally behind Y 363.8, X 116.8..122.5, where the PWM board crosses it. Lid lip relieved over X 92.5..122.5 near the top wall.
- Lid: the 4 dia 3.4 holes and the wire slot for r3_17c removed. Both busbar studs (+12V Z 124, GND Z 83) moved from X 90 to X 74 with their hardware. Ring lugs reach X 65.23, 2.43 mm from the left wall inner face X 62.8. Insulating divider shortened from X 65.6..116.9 to X 65.6..92.3 (1.2 mm before the board), still between the two studs.
- Top wall X stepper slot at X 70 widened from 6.5 to 11.0 (X 64.5..75.5) for the 4-core X stepper cable plus the two take-up gearmotor wires; 1.7 mm to the left wall inner face X 62.8. Lid pinch tab widened to X 64.8..75.2. Label now "X stepper 4-core + take-up gearmotor 2 wires".
- Files: `_rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl` MD5 `c1ff072af2029ead715e64ac442e59fd`, watertight, 1 body, 119.18 cm3. `_rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl` MD5 `c3376c5f7d856bff34838caa31e189cb`, watertight, 1 body, 45.14 cm3. World orientation unchanged (same as before).
- Clearances checked: no overlap of the PWM board, components, shaft or nut with the base, lid, Logic board parts or busbar hardware. Shaft to hole 0.19 mm radial; board to lid tabs 0.4 mm; components to lid 0.8 mm.
- Viewers: `viewer_scene.json` updated (r3_17a, r3_17b, busbar hardware, PWM items; r3_17c, pwm_bolts, pwm_capnuts removed; all other items byte-identical). Master assembly page page, enclosure page page, wire management page page and dashboard page updated. X-Gantry page and offline X-Gantry viewer do not show the enclosure.
- Drawing: `project files and `.pdf`.
- Not sent to print.

## Rev 3.8o (Dec 27 2026): take-up spool r3_10d shrunk to 12 mm barrel, 18 mm flanges ()
Snapshot: `_archive/pre_ld133_small_spool_20261227_2311.zip`.
- the designer asked the diameter of the take-up wheel and to make it as small as possible. Previous r3_10d: 28 mm barrel, 32 mm flanges.
- New `r3_10d_direct_drive_takeup_spool_x1.stl`, MD5 `4ecc9d000dd5e08e1a889de3778f1784`: barrel OD 12.0, flanges OD 18.0, axial X 140.6..151.4 unchanged (shaft tip 151.5). -X flange 1.6 thick, +X flange 0.9 thick, inner face X 150.5. D-bore dia 8.25, flat at 7.25, flat on +Z, unchanged.
- Wall from the 8.25 bore to the 12 mm barrel is 1.875 mm. Radial winding depth is 3.0 mm (flange radius 9 minus barrel radius 6), was 2.0 mm.
- Spool radius is now `SP_BARREL_D` / `SP_FLANGE_D` in `takeup34.py`, independent of `TK_R`. `TK_Y`, `TK_Z` and the motor position are unchanged. r3_10 unchanged, MD5 `8b245412842d7638d147e9a090349456`.
- Return wire in `scene_rev3.py`: rear pulley wrap now continues to 3.834 deg, then the wire follows the rear-side external common tangent to the 12 mm barrel, touching it at Y 273.19, Z 136.40. Lower path through the sleeve and rear pulley is unchanged.
- Clearances: tangent to r3_09 1.50 mm, to r3_10 10.08 mm, to the rear bolt 5.68 mm. Spool to r3_10 1.0 mm, to r3_09 7.8 mm, to r3_08 15.8 mm, to the motor 4.1 mm. The wire tube overlaps the barrel by its own 0.32 mm radius at the contact point, same as the previous design.
- Wire speed on the bare 12 mm barrel, 60 RPM at 100% PWM: 15.1 mm/s at 40%, 26.4 mm/s at 70%, 37.7 mm/s at 100%. Full to the 18 mm flanges: 22.6, 39.6, 56.5 mm/s.
- STL orientation matches the previous file: assembly orientation shifted to the origin, axis along X, -X flange at X 0, D flat on +Z. Bounds 10.8 x 18.0 x 18.0. Watertight, one body, volume 1.04 cm3.
- Viewers: `viewer_scene.json`, offline `wire_edm_rev35_x_gantry_viewer.html`, X-Gantry page page and master assembly page page: only `spool_take` and the return wire (`wire_return`, `wire_ret` on the X-Gantry views) changed. Mesh indices checked local. Enclosure page page and wire management page page do not show this spool.
- Render: `project files
- Print: the print coordinator started a combined print at 11:50 PM ET Dec 27: two hose kink relief sleeves, one M8 spacer, and one r3_10d 12 mm direct-drive take-up spool. Estimated 1 h 3 min, 25.75 g Hyper PLA, no supports or brim.

## Rev 3.8n corrected (Dec 27 2026): PWM controller in r3_17c shallow housing on the outside of the lid
Snapshots: `_archive/pre_ld132_pwm_fix_20261227_2200.zip`; lid before this fix `_archive/r3_17b_unified_enclosure_lid_x1_rev38n_pre_ld132.stl`.
- Photo re-read: the potentiometer is the metal knurled shaft on the left. The yellow rectangle on the right is a two-lead component soldered to the opposite PCB edge, kept as built. There is no knob. The earlier model had this backwards.
- 44.56 mm measured runs from the left edge of the PCB / pot body to the outer edge of the yellow component. PCB about 30.0 x 28.0 mm (photo-scaled estimate, 11.0 px/mm).
- Hung perpendicular inside, 44.56 mm is longer than the 38.2 mm cavity (lid inner Y 381.4 to back inner Y 343.2), so the unchanged board lies flat inside new part r3_17c, a shallow cover on the outside of the lid over the Logic bay.
- r3_17c bounds X 72.0..122.36, Y 384.2..401.4 (17.2 tall), Z 78.6..128.4. Walls 2.4, roof 2.4. Board component side toward the lid, PCB Y 395.4..397.0. Pot axis Y 397.4, Z 103.5. Pot bushing through the -X wall (dia 7.5, estimated M7), clamped by its own nut outside; shaft tip X 62.5, bare, accessible.
- Fixing: 4 x M3x10 from inside through the lid into M3 captive nuts in four tabs (5.90 mm slots), bolts at X 76.2 and 114.5, Z 82.6 and 124.4. Tabs avoid the busbar stud heads at X 90, Z 83 and 124 (gap about 1.5 mm).
- Lid r3_17b: old dia 7.5 hole at X 101.2, Z 91.6 and both ribs removed (matches the pre-PWM lid except new features). Added the 4 dia 3.4 holes and a wire slot X 88.4..100.4, Z 99.5..107.5.
- Files: `_rev37_enclosure/r3_17c_pwm_housing_x1.stl`, lid `_rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl`. Base unchanged.
- Drawing: `project files and `.pdf`.

## Rev 3.8m corrected (Dec 27 2026): printable direct-drive take-up spool r3_10d
Snapshot: `_archive/pre_ld131_takeup_spool_20261227_2230.zip`.
- The restored `spool_take` was a placeholder tube with a 6.0 mm bore and no printable STL. No earlier printable direct-drive spool existed.
- New `r3_10d_direct_drive_takeup_spool_x1.stl`: barrel OD 28.0, flanges OD 32.0, X 140.6..151.4 (shaft tip 151.5). -X flange 1.6 thick, +X flange 0.9 thick with inner face X 150.5, clear of the return wire which ends at X 150.32. D-bore dia 8.25, flat at 7.25, flat on +Z, same as pinion r3_10b.
- Clearances: r3_10 face 1.0, r3_09 0.8, r3_08 8.8, motor 4.1 mm. r3_10 unchanged. Prints -X flange on bed. Added to build_rev3.py PARTS as `build_10d()`.
- Drawing: `project files and `.pdf`.
- Nothing printed and the print coordinator was not contacted.

## Rev 3.8n (Dec 27 2026): PWM speed controller mounted on the r3_17b lid ()
Snapshot before this change: `_archive/pre_ld131_pwm_lid_20261227_2140.zip`. Previous lid also kept as `_archive/r3_17b_unified_enclosure_lid_x1_pre_pwm_ld131.stl`.
- the designer sent a photo of the red PWM motor controller with the side potentiometer and wrote that the lid should be updated so it can mount to the lid, placed wherever there is the best clearance.
- Mount: the board hangs vertically under the r3_17b lid. The potentiometer threaded bushing passes through the lid and is clamped by its own nut on the outside, so the knob is accessible from the rear.
- Location: Logic bay, +X of the busbar studs and below the insulating divider. Pot axis X 101.2, Z 91.6. Board plane parallel to YZ, component side facing +X so the terminal screws stay reachable when the lid is off. This spot is open from the lid inner face down to the low Logic components (about 31 mm), and it is clear of the vents, lid screws, pinch tabs and zip-tie posts. Outside the lid, nothing behind the lid crosses the knob; the moving X carriage stays in front of the enclosure (its rearmost parts reach about Y 360, lid outer face Y 384.2).
- Measured: 44.56 mm overall, from the tip of the potentiometer shaft to the outer edge of the yellow knob (the designer's caliper).
- Estimated, photo-scaled against that 44.56 mm: board about 21.3 mm from the pot edge to the opposite edge and 19.2 mm along the pot edge. A published 30 x 24 x 15 mm size found for a similar 5 A PWM module was not confirmed as this HiLetgo board and is larger than the photo scale, so it was not used as the model size. The dia 7.5 mm bushing hole is an estimate for an M7 bushing; confirm the bushing diameter before printing.
- Lid changes: one dia 7.5 mm hole, plus two ribs on the solder side (-X) of the PCB, one on each side of the pot axis, 2.2 mm thick, projecting 6.0 mm inward from the lid inner face, 0.35 mm clearance to the PCB. They stop the board rotating about the bushing. The component side is left open for the terminals.
- Existing lid features preserved. Boolean check against the previous lid: removed material is only the hole (123.35 mm3, bounds X 97.45..104.95, Y 381.4..384.2, Z 87.85..95.35); added material is only the two ribs (92.4 mm3).
- `_rev37_enclosure/r3_17b_unified_enclosure_lid_x1.stl`: MD5 `f5e16953803929e7aad625aacc00aa3f` (was `5b0931aea0597339181de3a8075e372a`). Watertight, single body, volume 45.06 cm3. Base `_rev37_enclosure/r3_17a_unified_enclosure_base_x1.stl` unchanged, MD5 `bd5c6ca2a1ae89e963d0c179a6652c68`.
- `enclosure37_unified.py` adds `pwm_lid_features()` and `pwm_hardware()` (pwm_pcb, pwm_parts, pwm_shaft, pwm_nut, pwm_knob). `scene_rev3.py` adds those hardware items.
- Clearances of the modeled controller: 0.94 mm to the Logic sense terminal, 1.64 mm to the GND ring lugs, 3.55 mm to the TC4420, 5.4 mm to the base. No overlaps.
- Viewers: `viewer_scene.json` lid replaced and PWM items added. The offline X-Gantry viewer and the X-Gantry page do not include the enclosure, so they are unchanged. Master assembly, Unified 3-Board Enclosure page, wire management page (box model of the lid) and dashboard updated.
- Nothing printed and the print coordinator was not contacted.

## Rev 3.8m (Dec 27 2026): take-up restored to direct drive, Rev 3.7 spur gears removed ()
Snapshot before this change: `_archive/pre_ld131_direct_drive_20261227_2123.zip` (r3_10, r3_10b, r3_10c, r3_08, r3_08f, r3_18 STLs, build_rev3.py, scene_rev3.py, takeup34.py, gears37.py, r3_lib.py, MANIFEST.md, viewer_scene.json, offline X-Gantry HTML, export_viewer_scene.py, audit_wire.py, master / X-Gantry / wire management / dashboard page sources).
- the designer (9:17 PM ET): "revert the gear motor mount to no spur gear style we had ealier". The last actual direct-drive design before the Rev 3.7 4:1 spur stage is Rev 3.6g: the take-up spool (28 mm OD barrel) sits directly on the +X shaft of the upright 5840-31ZY. No file, manifest entry or memory record shows a later built direct-drive design or a the designer decision for a 16 mm OD spool, so the Rev 3.6g geometry was restored.
- `r3_10_worm_takeup_bracket_x1.stl`: Rev 3.7 forward/down axle arm, printed dia 6.0 journal and axle captive-nut slot removed. `build_10()` no longer calls `gears37.axle_features`. The rebuilt STL is byte-identical to `_archive/r3_10_worm_takeup_bracket_x1_pre_rev37.stl` (Rev 3.6g). Engineering bounds X 128.0..172.0, Y 246.0..292.0, Z 117.5..187.0. Volume 17.184 cm3. Print extents 44.0 x 69.5 x 46.0, `yrear`, watertight, single body, `check_overhangs == []`. MD5 `8b245412842d7638d147e9a090349456` (was `b646da16faf10bed96322a259eea5945`).
- Removed from the active parts: `r3_10b_takeup_pinion_x1.stl` (MD5 `e21878136b4dc867de68c6734cbd42af`) and `r3_10c_takeup_geared_spool_x1.stl` (MD5 `6dc83a9cf973478b7140d84b5a90b84d`), moved to `_archive/r3_10b_takeup_pinion_x1_rev37_superseded_ld131.stl` and `_archive/r3_10c_takeup_geared_spool_x1_rev37_superseded_ld131.stl`, and dropped from `PARTS`. `gears37.py` is kept in place but no longer used by the build or scene.
- `takeup34.py` restored to its pre-Rev 3.7 content: `spool_take` (28 mm OD, X 140.6..151.2) on the +X shaft replaces `pinion_take`, `gspool_take`, `axle_bolt`, `axle_nut`. Motor position unchanged (shaft axis Y 267.2, Z 136.0).
- `scene_rev3.py`: return wire back to the Rev 3.6g path after the rear pulley: wrap continues to the pulley rear point, then straight up the stem at Y 281.2 to the spool rear (Z 136.0). The Rev 3.8c/3.8d lower path (sleeve wrap, vertical cutting wire) is unchanged.
- Fasteners: unchanged 3 x M3x12 from r3_10 into side-entry M3 captive-nut slots in r3_08 at (133, 182), (167, 182), (167, 144), plus 4 x M4 gearbox bolts. The Rev 3.7 M3x20 axle bolt and its captive nut are gone. No new fasteners.
- Speeds on the 28 mm barrel, direct drive, motor RPM proportional to PWM: 40% PWM (24 RPM) 35.2 mm/s (2.11 m/min); 70% (42 RPM) 61.6 mm/s (3.69 m/min); 100% (60 RPM) 88.0 mm/s (5.28 m/min). Rev 3.7 geared: 8.8 / 15.4 / 22.0 mm/s.
- Checks: collisions involving p10, spool_take, motor_take, shaft_take: 0 on plate and small variants across X travel -70..+70 mm. Remaining overlaps are intended contact: return wire into the spool it winds onto (0.252 mm3), and the wire inside the rear pulley and sleeve it wraps. Clearances: spool to p09 2.8 mm, spool to r3_10 1.0 mm, spool to r3_08 10.8 mm.
- Unchanged: r3_08 `d2d4883d1fcc78909575062933761f4a`, r3_08c `6781e4deb842769cdb4b77ef5716712f`, r3_08d `897a60ca3170170e1120adf23447934b`, r3_08e `3c3ead78a35a882a20e435fbbb201778`, r3_08f `973766b87b4be9f02bbd711a3b7754a7`, r3_09 `b9bf01ba3f9d811288c3e7df583e4829`, r3_18 `9430d091ab090c54d05c5c479ee29e0d`. The restored bracket uses the same 3-bolt triangle as the Rev 3.7 bracket, so the current carriage needs no change.
- Viewers: `viewer_scene.json`, offline `wire_edm_rev35_x_gantry_viewer.html`, X-Gantry page page and master assembly page page: p10 and the return wire replaced, `spool_take` put back, pinion, geared spool, axle bolt and axle nut removed, Rev 3.7 notes on the X-Gantry views replaced. All other items unchanged. On the master page and `viewer_scene.json`, the corner bracket p18 had stale global indices left over from the Rev 3.8l update (shifted by 116 and 1 vertices), so it was drawn from the wrong vertices; its indices were reset to local so p18 displays correctly again. Wire management page page shows only wiring and has no take-up geometry or gear text, unchanged.
- Drawing: `project files and `.pdf`.

## Rev 3.7 (Dec 26 2026): 4:1 printed gear reducer for the wire take-up
the designer asked for more granular, stall-free wire-feed control from the 12V 60 RPM 5840-31ZY and the HiLetgo 5A PWM. A parallel printed spur stage now sits between the motor shaft and the take-up spool.

### Gear stage
- Ratio 4:1: 12T pinion `r3_10b` driving 48T geared spool `r3_10c`. Module 1.5 mm, 20 deg pressure angle, true involute flanks. Total circumferential backlash 0.28 mm (tooth thinning shared by both gears). Minimum mesh gap 0.12 mm, zero overlap.
- Pitch diameters 18.0 / 72.0 mm, tip diameters 21.0 / 75.0 mm, root diameters 14.25 / 69.75 mm. Centre distance 45.0 mm.
- Motor and r3_10 stay in place (pinion axis Y 267.2, Z 136.0). The driven axis is 225 deg from the pinion (down and forward) at Y 235.38, Z 104.18. A 48T gear straight forward would hit r3_08c; the down-forward position clears r3_09 by 4.97 mm and r3_08c by 5.43 mm.
- `r3_10b_takeup_pinion_x1.stl`: 12T gear X 140.6..145.4 plus retention collar to X 150.6 (shaft tip 151.5). D-bore 8.25 mm with flat at 7.25 mm (0.25 mm print clearance on the 8 mm D-shaft, 7.0 mm across flat). Held by snug press fit on the D-flat; the hub is too small for a captive nut, so no set screw. Prints flat (axis along Z), support-free.
- `r3_10c_takeup_geared_spool_x1.stl`: one piece. The 48T gear face is the -X flange (X 140.6..145.4), spool barrel 28.0 mm OD, groove X 145.4..153.9 (8.5 mm wide, centred at X 149.65, inside the return-wire plane X 146..150), then a 45 deg tapered +X lip to OD 32.4 at X 156.1. Bore 6.5 mm on the 6.0 mm printed journal (0.25 mm radial running clearance). Prints `xface` (gear -X face on bed), support-free.

### Axle on r3_10
- `r3_10_worm_takeup_bracket_x1.stl` gains a forward/down arm (from Y 222, down to Z 96.2) ending in an R 8.0 axle boss, plus a stationary printed journal dia 6.0 from X 139.6 to X 156.5.
- Axle hardware, all already on hand: 1 x M3x20 bolt from +X through the journal, threaded into 1 x M3 captive nut (5.80 mm slot, side entry from -Y, slot X 135.6..138.4) in the arm. Bolt tip reaches X 136.5, about 1.9 mm into the nut. Nothing threads into plastic. No new purchases.
- The 3-bolt triangle mount to r3_08 (133, 182), (167, 182), (167, 144) and the 4 x M4 motor holes are unchanged. Prints `yrear`, support-free.

### Wire path and speeds
- The return wire leaves the rear pulley (centre Y 271.2, Z 16.5) at about (Y 279.2, Z 22.5) and runs straight on the internal tangent to the 28 mm spool core, arriving near (Y 224.2, Z 95.8). Clearance to r3_09 on that straight run is over 3.5 mm; the minimum wire-to-r3_09 gap of 1.48 mm is on the unchanged lower under-pass (old vertical run was 1.18 mm).
- Speeds on the 28 mm core, assuming motor RPM scales with PWM: 40% PWM (24 RPM motor, 6.0 RPM spool) 8.8 mm/s; 70% (42 / 10.5 RPM) 15.4 mm/s; 100% (60 / 15 RPM) 22.0 mm/s. As wire builds on the spool the speed rises, same as before.

### Files
- `r3_10_worm_takeup_bracket_x1.stl`: engineering bounds X 128.0..172.0, Y 222.0..292.0, Z 96.18..187.0. Volume 23.688 cm3. MD5 `b646da16faf10bed96322a259eea5945`. `yrear`, watertight, single body, `check_overhangs == []`. Print extents 44.0 x 90.8 x 70.0.
- `r3_10b_takeup_pinion_x1.stl`: engineering bounds X 140.6..150.6, Y 256.97..277.43, Z 125.77..146.23. Volume 1.333 cm3. MD5 `e21878136b4dc867de68c6734cbd42af`. `flat`, watertight, single body, `check_overhangs == []`. Print extents 10.0 x 20.5 x 20.5.
- `r3_10c_takeup_geared_spool_x1.stl`: engineering bounds X 140.6..156.1, Y 197.93..272.83, Z 66.73..141.63. Volume 25.595 cm3. MD5 `6dc83a9cf973478b7140d84b5a90b84d`. `xface`, watertight, single body, `check_overhangs == []`. Print extents 74.9 x 74.9 x 15.5.
- New module `gears37.py` (involute generator, pinion, geared spool, axle arm, return-wire tangent). `build_rev3.py` builds r3_10 with the arm and exports r3_10b and r3_10c. `takeup34.py` replaces `spool_take` with `pinion_take`, `gspool_take`, `axle_bolt`, `axle_nut`. `scene_rev3.py` routes the return wire to the new spool.
- Collisions involving r3_10, r3_10b, r3_10c, motor_take, shaft_take, the axle bolt/nut and the return wire: 0 on plate (198 items) and small (195 items), and 0 across X travel -70..+70 mm. The only overlaps are the return wire inside the pulley and bearing it wraps (p09b 6.28 mm3, brg_front 2.88 mm3), which is the intended wrap contact, plus the pinion on its own shaft.
- Clearances: pinion to r3_10 plate 1.0 mm, spool to journal 0.25 mm radial, spool to p09 4.97 mm, spool to r3_08c 5.43 mm.
- Preview: `_rev37/rev37_geared_takeup.png`.
- Viewers: offline HTML, X-Gantry page and master assembly page updated with p10, the pinion, geared spool, axle bolt and nut, and the new return wire. Master `META.wires = []`.
- Archived before this change with suffix `_pre_rev37`: `r3_10_worm_takeup_bracket_x1.stl`, `build_rev3.py`, `scene_rev3.py`, `takeup34.py`, `MANIFEST.md`, `wire_edm_rev35_x_gantry_viewer.html`, and both Canvas TSX snapshots.

## Rev 3.6j (Dec 25 2026): r3_08c nozzle holder rebuilt solid, no pinched neck
the designer noted the Rev 3.6i nozzle holder was held by about a layer of filament. The Rev 3.6i nose trim had cut the lower nozzle boss and the pulley cheek back to the R 12 nose semicircle, leaving a thin sliver just behind the tip (at Y 180.6 the boss spanned only X 148.42..151.58). The previous STL is archived as `_archive/r3_08c_upper_nozzle_holder_x1_rev36i_pre_rev36j.stl`.

- `r3_08c` is rebuilt additively: solid D-column (R 12.0 semicircle centred at Y 192.5, Z 98..188), top mating shelf X 138..162, Y 192.5..207.5, Z 180..188 matching the r3_08d nose, full-width lower nozzle boss (X 138..162, Y 164..192.5, Z 98..103.5, rounded front), and left pulley cheek (X 138..147.6) running from the R 7.0 pulley nose back to Y 192.5. No plan trim at Y 180.5.
- Kept: MK8 press-fit hex pocket 6.18 mm AF x 3.0 mm deep in the 5.5 mm boss, 6.0 mm bore, convex top arc from (Y 180.5, Z 188) into the R 7 pulley ear, concave R 2.5 underside fillet, 4 top bolt holes, F3 axle bore, supply-wire slot and fan.
- Cross-section at Y 180.5: lower boss (Z 98..103.5) area 132.00 mm2, X 138.00..162.00 (24.00 mm wide). Pulley cheek (Z 168..185) area 163.20 mm2, X 138.00..147.60 (9.60 mm wide). Whole-part section at Y 180.5 is 356.2 mm2, the minimum between Y 180.5 and 192.5.
- `r3_08c_upper_nozzle_holder_x1.stl`: engineering bounds X 138.0..162.0, Y 164.0..207.5, Z 98.0..188.0. Volume 26.471 cm3. MD5 `f1dad5bd8450ce59cc580397c8699381`. Prints `xface`, watertight, single body, `check_overhangs == []`. Print extents 43.5 x 90.0 x 24.0.
- Clearances to r3_08c: F3 pulley 0.400 mm, supply wire 1.400 mm, cut wire 2.600 mm. Overlap with F3 bolt, F3 nut, F3 pulley, supply wire and cut wire: 0.
- Collisions involving r3_08c or r3_08d: 0 on plate (195 items) and small (192 items).
- r3_08d unchanged (MD5 `d74a3e1bc1746b763e9a543498f73b72`).
- Preview: `_rev36j/rev36j_r3_08c_solid.png`.
- Viewers: offline HTML, X-Gantry page and master assembly page updated with p08c. Master `META.wires = []`.

## Rev 3.6i fix (Dec 25 2026): straight tangent arm nose, rooted pulley cheek
Archived the rejected Rev 3.6i files in `_archive/` with suffix `_rev36i_pre_fix`. This fix replaces that rejected preview.

- `r3_08d`: the top ramp is one straight line from the rear flange (Y 292, Z 228), slope 0.225055, until it is tangent to the front nose crown. The horizontal plateau and S-wave from the earlier C1 blend are gone. The 3-sided rounded nose and the Rev 3.6h plan taper are unchanged.
- `r3_08c`: the R 12.0 mm nose trim stays on the top mating shelf and the exposed right corner. The left pulley cheek is restored up to Y 180.55 so the cheek root is not sliced at Y 180.5. The vertical stem and lower nozzle boss stay joined through the tip. The shelf gap between the cheek and the nose is bridged on the -X side of the supply wire.
- `r3_08c`: the pulley-ear top is one convex arc from (Y 180.5, Z 188) to the front-top of the R 7.0 mm pulley circle. The concave R 2.5 mm underside fillet at Z 166 is kept.

- `r3_08d_upper_arm_x1.stl`: engineering bounds X 126.0..174.0, Y 180.5..292.0, Z 188.0..228.0. Volume 70.652 cm3. MD5 `d74a3e1bc1746b763e9a543498f73b72`. Prints `yrear`, watertight, single body, `check_overhangs == []`. Print extents 48.0 x 40.0 x 111.5.
- `r3_08c_upper_nozzle_holder_x1.stl`: engineering bounds X 138.0..162.0, Y 164.0..207.5, Z 98.0..188.0. Volume 21.109 cm3. MD5 `368383dffa765ce94ad32a24e6cd380c`. Prints `xface`, watertight, single body, `check_overhangs == []`. Print extents 43.5 x 90.0 x 24.0.
- Clearances: F3 pulley to r3_08c 0.050 mm, supply wire to r3_08c 0.555 mm, cut wire to r3_08c 2.600 mm, take-up motor to r3_08d 2.219 mm. F3 bolt overlap with r3_08c 0. Supply wire overlap with r3_08c 0.
- Collisions involving r3_08c or r3_08d: 0 on plate (195 items) and small (192 items).
- Preview: `_rev36i/rev36i_r3_08d_08c.png`.
- Viewers: offline HTML, X-Gantry page, and master assembly page updated with p08c and p08d. Master `META.wires = []`.

## Rev 3.6i (Dec 25 2026): r3_08d nose blend and r3_08c rounded nose, pulley arc, underside fillet
Archived before this change in `_archive/` (suffix `_rev36h_pre_rev36i`): `r3_08d_upper_arm_x1.stl`, `r3_08c_upper_nozzle_holder_x1.stl`, `build_rev3.py`, `MANIFEST.md`, and `wire_edm_rev35_x_gantry_viewer.html`.

### Change
- `r3_08d`: the straight top ramp now leaves the nose crown at Y 192.5 with zero slope and joins the straight ramp at Y 220.5 with matching slope, so the convex kink at the nose seam is gone. The 3-sided rounded nose and the Rev 3.6h straight plan taper are unchanged.
- `r3_08c`: the front upper body is clipped in plan to the R 12.0 mm nose semicircle mirrored across the tip Y 180.5, so the square corners at X 138 and X 162 no longer poke past the blue nose. A short neck below Z 166 keeps the part one body through the tip, clear of the F3 pulley.
- `r3_08c`: the sharp top step above the pulley ear is replaced by one convex curve from Z 188 into the ear crown, tangent at both ends.
- `r3_08c`: the sharp notch under the pulley ear is replaced by a concave R 2.5 mm fillet tangent to the underside slope and the cheek rear face. The small rectangular gap at Y 179.9..180.0, Z 166.3..166.5 is closed.
- The 4 top bolt holes stay open.

### Result
- `r3_08d_upper_arm_x1.stl`: engineering bounds X 126.0..174.0, Y 180.5..292.0, Z 188.0..228.0. Volume 69.849 cm3. MD5 `c11a9c853e86e367d83909058e1cacd1`. Prints `yrear`, watertight, single body, `check_overhangs == []`. Print extents 48.0 x 40.0 x 111.5.
- `r3_08c_upper_nozzle_holder_x1.stl`: engineering bounds X 138.0..162.0, Y 164.0..207.5, Z 97.5..188.0. Volume 19.727 cm3, down from 26.567 cm3 in Rev 3.6h. MD5 `61a8beb6fe313f0e7cd2d6854adace03`. Prints `xface`, watertight, single body, `check_overhangs == []`. Print extents 43.5 x 90.5 x 24.0.
- Clearances: F3 pulley to r3_08c 0.050 mm, F3 bolt 0.200 mm, supply wire 1.171 mm, cut wire 2.600 mm. Take-up motor to r3_08d 2.219 mm. Wire fan to r3_08d 2.111 mm. All overlaps 0.
- Collisions involving r3_08c or r3_08d: 0 on plate (195 items) and small (192 items).
- Rear flange captive-nut region of r3_08d is unchanged from Rev 3.6h (960 sample points identical).
- Preview: `_rev36i/rev36i_r3_08d_08c.png`.
- Viewers: offline HTML, X-Gantry page, and master assembly page updated with p08c and p08d. Master `META.wires = []`.

## Rev 3.6h (Dec 25 2026): r3_08d straight plan taper from the nose to the rear flange
Archived before this change in `_archive/` (suffix `_rev36g_pre_rev36h`): `r3_08d_upper_arm_x1.stl`, `build_rev3.py`, `scene_rev3.py`, `MANIFEST.md`, `wire_edm_rev35_x_gantry_viewer.html`, and both Canvas TSX snapshots. Only `r3_08d` geometry changed.

### Change
- Replaced the stepped shoulder at Y 205..213 and the left motor-notch jog at Y 244..250 with one straight plan taper on each side, from the R 12.0 mm nose tangents at Y 192.5 to the rear flange front at Y 284.0.
- Left (-X): X 138.0 at Y 192.5 to X 136.0 at Y 284.0.
- Right (+X): X 162.0 at Y 192.5 to X 170.0 at Y 284.0.
- The vertical-side + elliptical-arch cross-section is carried along this asymmetric width. The 3-sided nose dome, the match to r3_08c, the unstepped top ramp, the upward bottom taper, and all 8 M3x14 captive-nut slots are unchanged.
- Rear flange stays X 126..174, Y 283.5..292.

### Result
- `r3_08d_upper_arm_x1.stl`: engineering bounds X 126.0..174.0, Y 180.5..292.0, Z 188.0..228.0. Volume 70.15 cm3, down 11.61 cm3 (-14.2%) from Rev 3.6g 81.76 cm3. MD5 `4fcc1c3322b364aa969dddf490e771b5`. Prints `yrear`, watertight, single body, `check_overhangs == []`.
- Motor cylinder clearance: left edge X 136.72 at Y 251.7 and X 136.03 at Y 282.7, motor cylinder X max 134.15. Minimum 3D gap to `motor_take` 2.22 mm.
- Wire-fan minimum gap 2.11 mm, overlap 0.
- p08d collisions: 0 on plate (195 items) and small (192 items). All 8 M3x14 bolts have 0 overlap with the arm.
- Nose slots remain side-open. Floor wall from outer edge to bolt bore is about 3.4 mm. Rear slot front wall 3.3 mm to the slot, blind-bore front wall 2.0 mm, rear wall 2.4 mm.

## Rev 3.6g (Dec 25 2026): Annotated CAD Edits (Seamless 3-Sided r3_08d Nose, Unstepped Tapered Arm, Matched r3_08c + Press-Fit MK8 Boss, Lowered r3_10 + 3rd M3 Screw)
Archived before this change in `_archive/` (suffix `_rev36f_pre_rev36g`): `build_rev3.py`, `scene_rev3.py`, `takeup34.py`, `r3_lib.py`, `MANIFEST.md`, `wire_edm_rev35_x_gantry_viewer.html`, `xgantry_page_rev36f_pre_rev36g.tsx`, `master_page_rev36f_pre_rev36g.tsx`, and the 5 modified STLs (`r3_08`, `r3_08c`, `r3_08d`, `r3_09`, `r3_10`). Unmodified parts (`r3_05`, `r3_05b`, `r3_06`, `r3_07`, `r3_07b`, `r3_08e`, coupon) were left untouched.

### Part & Joint Changes
1. **`r3_08d` (Upper Arm, prints `yrear`):**
   - **Seamless 3-sided nose dome:** Front nose (`Y <= 192.5`, front tip `Y = 180.5`) half-revolved from the exact vertical-side (`Z 188.0..197.4`, `r = 12.0 mm`) + elliptical-arch (`Z 197.4..205.15`) cross-section on all 3 sides (`-X`, `+X`, `-Y`) with zero transition step.
   - **Unstepped top ramp & straight upward bottom taper:** Top shoulder `h(y)` ramps linearly `197.4 -> 224.5` and crown `c(y)` ramps linearly `205.15 -> 228.0` from `Y = 192.5` to `292.0`. Bottom tapers straight upward from `(Y 207.5, Z 188.0)` to `(Y 292.0, Z 200.6)` (above `wire_fan` `Z <= 200.40`), eliminating the hanging rear-bottom corner and the wire-tunnel bolt row (`Z = 194`).
   - **Compact M3x14 captive-nut stack-ups:** 4 x M3x14 rear flange bolts (`dx = +-16`, `Z = 206, 218`; `2.4 mm` rear wall, `2.80 mm` slot `Y 286.8..289.6`, `2.0 mm` front wall in `8.5 mm` flange) and 4 x M3x14 nose bolts (`dx = +-7`, `Y = 194, 203`; `2.4 mm` floor, `2.80 mm` slot `Z 190.4..193.2`, blind bore top `Z 195.0`).
2. **`r3_08c` (Upper Nozzle / Pulley Holder, prints `xface`):**
   - **Matched top mating profile:** Top plate (`Z 180..188`, `X = XC +- 12`) matches `r3_08d`'s exact semicircular nose (`R = 12.0` at `Y = 192.5`, front tip `Y = 180.5`, `+0.5 mm` clear of F3 pulley) with flush `X = 138..162` stem.
   - **Rounded F3 pulley holder nose:** `R = 7.0 mm` circular nose centered on the F3 axle (`Y = 175, Z = 175`), support-free in `xface`.
   - **Press-fit MK8 nozzle boss:** Caliper-measured MK8 (`13.50 mm` OAL, `5.98 mm` hex AF, `5.5 mm` tip cone, `3.0 mm` hex, `5.0 mm` M6x1.0 thread; `NOZ_TIP_Z = 95.0`, `LEDGE_Z = 100.5`). Boss is `5.5 mm` tall (`Z 98.0..103.5`): `2.5 mm` seat ring (`6.0 mm` cone clearance bore) + `3.0 mm` tight `6.18 mm` AF hex press-fit pocket (`+0.20 mm` interference fit on `5.98 mm` brass hex, apexes along `+-X` for support-free `xface`). Leaves full **`5.0 mm`** M6 thread (`Z 103.5..108.5`) exposed above the boss for the `-` EDM ring terminal (`0.8 mm`) + M6 washer (`1.0 mm`) + M6 thin nut (`3.2 mm`).
3. **`r3_10`, `r3_08`, & `r3_09` (Lowered Take-Up Mount + 3rd M3 Screw):**
   - Lowered entire `r3_10` motor mount + 5840-31ZY gearbox + take-up spool by **`14.0 mm`** (`TK_Z: 150.0 -> 136.0`; gearbox top `Z 174.0`, bottom `Z 116.0` = `+13.2 mm` above `RIM_TOP_Z 102.8`; spool bottom `Z 122.0` = `+2.0 mm` above `r3_09` fairlead `Z 120.0`).
   - Added **3rd M3x12 bolt** on upper-left corner of `r3_08` at **`(X 133.0, Z 182.0)`** opposite `(167.0, 182.0)` and `(167.0, 144.0)` (`34 x 38 mm` triangle, all 3 into side-entry `5.80 mm` captive-nut slots in `r3_08` at `Y 294.6..297.4`), zero bolt-head interference (`+5.25 mm` above gearbox top, `+6.5 mm` behind motor cylinder).
   - Shifted `r3_09` lower hanger bolt `Z 126 -> 115` (`P09_BOLT_Z = (115.0, 146.0)`) and shifted `r3_09` `9.0 mm` M4 scallop to `Z = 125.0` (`2.6 mm` clear of `Z 115` slot) so all 4 M4 gearbox bolts clear cleanly from `+X`.
   - `r3_10` now prints `yrear` (rear flange flat on bed, teardropped X bores, 45 deg roofs on cradle-tie bolt notches), support-free.

### Modified STLs & Verification (all watertight, consistent winding, 1 body, `ovh=[]`, 0 collisions across plate & small + all fasteners)
| STL | Orient | Extents (mm) | Vol (cm3) | Tris | MD5 |
|---|---|---:|---:|---:|---|
| `r3_08_moving_c_frame_carriage_x1.stl` | `xface` | `57.0 x 124.0 x 48.0` | 66.91 | 6,256 | `02bd2ed7b97396ac99c15bf4554cb22b` |
| `r3_08c_upper_nozzle_holder_x1.stl` | `xface` | `43.5 x 90.0 x 24.0` | 26.57 | 3,072 | `62c4d930ff1a7a34de5275db2bdb1641` |
| `r3_08d_upper_arm_x1.stl` | `yrear` | `48.0 x 40.0 x 111.5` | 81.76 | 20,996 | `53fe40ae6d27fe5562dffcd6672e2f10` |
| `r3_09_lower_underpass_arm_x1.stl` | `xface` | `121.0 x 154.5 x 20.0` | 36.29 | 3,508 | `40a2fa300dc1b700cfaca1afbe59b6a0` |
| `r3_10_worm_takeup_bracket_x1.stl` | `yrear` | `44.0 x 69.5 x 46.0` | 17.18 | 4,412 | `8b245412842d7638d147e9a090349456` |

## Rev 3.6 (Dec 24 2026): Full Structural 5.80 mm M3 Captive-Nut Audit & X-Gantry Redesign
Archived before this change (suffix `_rev35f_pre_rev36`): `build_rev3.py`, `scene_rev3.py`, `MANIFEST.md`, `wire_edm_rev35_x_gantry_viewer.html`, `xgantry_page_rev35f_pre_rev36.tsx`, `master_page_rev35f_pre_rev36.tsx`, and all 9 modified STLs (`r3_05`, `r3_06`, `r3_08`, `r3_08c`, `r3_08d`, `r3_08f`, `r3_09`, `r3_09d`, `r3_10`).

### Engineering Rules Enforced
- **Zero bolts threading into plastic on structural joints.** Every structural printed joint uses M3 captive hex nuts: `5.80 mm` slot width across flats (calibrated on FT-5 Hyper PLA coupon for 5.43 mm AF / 6.27 mm AC / 2.4 mm thick M3 nuts), `2.80 mm` slot height, `3.3 mm` bolt clearance bore.
- **Max M3 bolt length <= 20 mm** across every structural joint, with full `>= 2.4 mm` nut engagement.
- **100% support-free Hyper PLA printability**, watertight single-body meshes, zero assembly collisions (195 scene items + 34 fastener/nut/dowel solids checked -> 0 collisions).

### Part & Joint Changes
1. **`r3_05` & `r3_06` (Y-carriages):** Bumped all 4 U-table leg M3 captive-nut slots from `5.60 mm` to `5.80 mm` (fits M3x16 or M3x20; stackup 11.4 mm to nut top). Audited `r3_05` <-> `r3_05b` and `r3_08` <-> `r3_08e`: both nut brackets share the steel MGN12H carriage block bolts (M3x12 directly into steel MGN12H, 3+6=9 mm plastic stackup) and bolt to the brass T8 flange (M3x10 into brass/nuts); zero plastic threading.
2. **`r3_08d` (Upper Arm) & `r3_08c` (Nozzle Holder) & `r3_08` (C-frame Carriage):**
   - Added 6 x `5.80 mm` side-entry M3 captive-nut slots in `r3_08d` rear flange (Y 286.2..289.0) for `r3_08` hanger bolts (6 x M3x16 entering from `r3_08` rear Y=300; stackup 8+3+2.4 = 13.4 mm, ends flush at Y=284).
   - Added 4 x `5.80 mm` side-entry M3 captive-nut slots in `r3_08d` (Z 192.0..194.8) for `r3_08c` nozzle holder bolts (4 x M3x16 entering from below `r3_08c` at Z=180; stackup 8+4+2.4 = 14.4 mm). Shifted nozzle-holder bolt row to `Y = 194.0, 203.0` (extended `r3_08c` top plate to Y=207.5) so all 4 bolts sit cleanly behind the `r3_08c` stem (Y 180..190) with unobstructed tool access from below.
   - Kept `r3_08c` solid single-nozzle (no upper guide nozzle boss, no stem pockets; MK8 M6 shank boss wall clear for M6 ring terminal + M6 nut).
3. **`r3_09` (Lower Underpass Arm) <-> `r3_08`:**
   - Added 2 x `5.80 mm` M3 captive-nut slots in `r3_09` flange (Y 286.2..289.0, open on `+X` print-up face -> zero overhang) for 2 x M3x16 entering from `r3_08` rear Y=300 (stackup 8+3+2.4 = 13.4 mm, flush at Y=284, 2.8 mm clear of return wire at Y=281.2).
   - Eliminated all floating hard-90 printing shelves in `xface` orientation: replaced bottom rail with 45 deg chamfered stiffening rail (X 157..160, Z 4..7), added 45 deg ramp to right vertical stem rib (X 151..155, 2.8 mm clear of wire), and added 45 deg ramp on fairlead `-X` side.
4. **`r3_10` (Worm Take-Up Motor Bracket ,  clean redesign from scratch):**
   - Compact rounded-corner silhouette (R6 corners, Y 246..292, Z 131.5..186.5, X 134..139.6) bearing flush full-height against `r3_08` hanger (Y=292).
   - Integrated rear mounting flange (X 134..159.5, Y 284..292, Z 173.8..182.2) with R4 concave plate-to-flange fillet and R3.5 corner rounding; removed awkward floating sharp gusset.
   - 2 x M3x16 through-bolts into 5.80 mm AF x 2.80 mm deep recessed hex captive-nut pockets on `r3_08` rear face (Y 297.2..300.0; stackup 8+5.2+2.4 = 15.6 mm). Round 8.4 x 2.5 mm M4 button-head counterbores preserved. Prints `xface`, 100% support-free.
5. **`r3_09d` (Ceramic 608-2RS Bearing Retainer Flanges x2):**
   - Dedicated integral `8.2 mm ID x 11.5 mm OD` inner-race spacer boss (Z 0..1.80, 0.50 mm proud of the 1.30 mm web) so the M8 bolt clamps strictly against the stationary inner race with 0.50 mm axial clearance to bearing seals and outer race.
   - Tapered 45 deg V-groove cheek around the 22 mm ceramic outer race (ID 22.50 mm = 0.25 mm radial clearance so 0.25 mm wire cannot wedge), leaving a 1.0 mm centered wire channel at X 149.5..150.5 and funneling out to 26.0 mm OD (0.5 mm clear of `r3_09` rib).
6. **`r3_08f` (Spool Cradle) & `r3_08` Dowels + Horizontal Ties:**
   - Removed the 2 x M3x14 vertical screws and holes from both `r3_08f` and `r3_08` completely.
   - Calibrated dowel bores for measured `4.99 x 16 mm` steel dowels: `5.08 mm` press/glue fit (blind 5.0 mm deep) in `r3_08`, `5.18 mm` snug slip fit (11.0 mm through tab+boss) in `r3_08f`.
   - Converted the 2 horizontal cradle tie bolts (`X = 143.0, 157.0, Z = 170.8`) to top-drop `5.80 mm` M3 captive-nut slots in `r3_08f` front tabs (Y 307.2..310.0) using 2 x M3x20 from `r3_08` hanger front (stackup 8+7.2+2.4 = 17.6 mm, reaches Y=312 inside tab ending at Y=313).
7. **Viewers Updated:** Standalone X-Gantry Page (`internal page`), Offline HTML (`wire_edm_rev35_x_gantry_viewer.html`), and Master 3D Assembly Page (`internal page`, also removing stale `nozzle_guide`, `cscrew_f0`, `cscrew_f1` and preserving `META.wires = []`).

# Desktop Wire EDM Rev 3.3 manifest (integrated box T-brackets, Dec 23 2026)

Rev 3.2 is backed up in _prev_rev32/. Frame: X right, Y rear, Z up, all mm. Printed in ABS, support-free. HOLD: nothing has been sent to the print coordinator; all STLs wait for the designer's approval.

## What changed from Rev 3.2
1. **Rear gusset slabs (r3_02a/b) removed, and only 6 T-plates are needed.** Four front 60 x 60 x 5 T-plates plus the two lower rear T-plates (tplr_bot_L/R). The two upper rear T-plates are gone: the Logic and Power boxes now sit low on the rear face and act as the upper rear T-brackets. All 6 T-plates are already printed.
2. **Box mounting = integrated T-bracket.** Each box base (r3_13 Logic, r3_11 Power) has a 5 mm rear plate flush with the box floor at Y 340 to 345 (the first layers on the bed, no overhang). The ears and 10 mm spacers are gone. Each bracket bolts with 2 M3 + sliding T-nuts into the beam rear T-slot (Z 138) and 2 M3 + sliding T-nuts into its column rear T-slot (see Box bracket section). Boxes were moved down 24 mm, in by 10 mm (back walls flush at Y 340 with column and beam rear faces) and 6 mm toward the centre.
3. **Strain relief.** Open-topped U-slots in the box walls, matching clamping teeth on the lids (r3_14 / r3_12). Gate+GND and Sense pass straight across the lane in aligned slots (Z 137 and 127).
4. **Power Board turned 180 deg** so every pad faces the Logic box. PSU pair enters through the bottom wall, spark pair leaves through the bottom wall (slot X 172.2, plane Y 386).
5. **50 W 10 ohm RX24 resistor** lies flat on the rear 2020 bar (bar_Rr), slanted 28.3 deg so both ears sit on the T-slot centreline (2 M3 screws + 2 sliding T-nuts). Lugs at X 131 / Y 346 (rear) and X 189 / Y 314 (front).
6. **Uno + CNC Shield V3 enclosure** r3_15a base + r3_15b vented lid (USB-B window, U-slots for X stepper, Y stepper and the 12 V pair, vents over both A4988 heatsinks). It is in the Enclosures toggle.
7. **Spool rides on the X carriage** (Rev 3.3e): r3_08f cradle on the saddle plate directly above the MGN12H, M8 axle along X at Y 336, Z 218 (moves with the wire). r3_17, r3_17b, r3_17c, pulleys F0/F1/F2 and the stretching span wire are gone (old STLs in _prev_spool_rear/); only F3 remains. Wire runs straight from the spool bottom to F3 through flared channels in r3_08 (hanger), r3_08c and r3_08d (underside groove).
8. **12 V distribution** is two 5-port Wago 221-415 lever nuts (+12 V and GND, 30 x 18 x 8.5 mm each), GND nut stacked on the +12 V nut, ports facing -Y.


## Rev 3.3e update (carriage spool)
- r3_08f spool cradle: print bbox 48 x 52 x 64.5 mm, 29.41 cm3, flat, 0 overhang flags, 0 bridge islands (offsets 0.17 and 0.23). Engineering bbox X 126..174, Y 300..352, Z 167..231.5. Fasteners: 2 M3 down into the saddle plate (X 137 and 163, Y 308.5), 2 M3 from the hanger front at X 141.5 and 158.5, Z 170, M8 x 60 axle with nylon-lock nut, felt drag washer left, plain washer right. Pointed-arch tunnels clear the X lead screw.
- r3_08: gusset triangle replaced by a solid saddle-to-hanger block; gabled wire window through the hanger; rear skirt has 45 deg ends; F2 pilot removed; pilots are teardrops; 0 bridge islands.
- r3_08c: gabled wire passage; nozzle bolts moved to X 143 and 157. r3_08d: widened to 40 mm behind Y 205 with an underside wire channel; nozzle holder pilots moved to X 143 and 157; take-up screws at X 129 and 134, Y 288 (heat-set inserts in r3_10). 0 bridge islands. r3_08c keeps 8 small slivers that were already there (9 before).
- r3_09: ribs run to the arch top (Z 120) and a 2.4 mm 45 deg fillet sits under the arch at the stem rear face. r3_10: 6 mm plate with 3 gusset ribs, flange shortened to X 94..137, corner relief against the 60 mm spool wire.
- Tank rim v4 loaded; TY = 166.3. Clearances: table legs 0.2 mm, J-arm stem 0.3 mm, r3_05 0.2 mm, r3_06 0.2 mm, r3_08 1.2 mm.
- Crossbar r3_07c now sits 14 mm further back so its M3 holes land inside the side Y-slots (yt+34); small variant has screws and T-nuts. On the Page it is the "Small-part crossbar" toggle (off by default; hides the plate clamps and blank while on).
- Audits: audit_rev3 plate nominal, extremes and 101-pose grid: 0.000 mm3 overlaps; small nominal and grid: 0; audit_cables grid: 0 cable overlaps, tightest 0.05 mm (lid teeth, intended); audit_wire as above.

## Parts (build_rev3.py, 24 STL files)
| file | qty | extents mm | print orientation | vol cm3 | est g ABS |
|---|---|---|---|---|---|
| r3_03x_x_motor_mount_x1.stl | 1 | 44 x 76 x 48 | xface (motor-plate face down) | 34.8 | 19.8 |
| r3_03y_y_motor_mount_x1.stl | 1 | 66.5 x 44 x 68 | yfront (motor-plate face down) | 35.2 | 20.1 |
| r3_04y_y_rear_end_block_trimmed_x1.stl | 1 | 34 x 62 x 53 | yrear | 16.5 | 9.4 |
| r3_05_y_left_riser_bridge_x1.stl | 1 | 85 x 66.7 x 48 | yfront | 80.0 | 45.7 |
| r3_05b_y_nut_tower_x1.stl | 1 | 18 x 18 x 23 | xface | 2.5 | 1.5 |
| r3_06_y_right_roller_yoke_riser_bridge_x1.stl | 1 | 110 x 70.4 x 60 | yfront | 120.1 | 68.7 |
| r3_07_stationary_u_table_x1.stl | 1 | 187.6 x 120 x 8 | flat | 40.7 | 23.3 |
| r3_07b_edge_clamp_bar_x2.stl | 2 | 9 x 24 x 6 | flat | 1.1 | 0.7 |
| r3_07c_small_part_crossbar_x1.stl | 1 | 170.6 x 20 x 8 | flat | 22.0 | 12.6 |
| r3_08_moving_c_frame_carriage_x1.stl | 1 | 57 x 124 x 48 | xface | 67.8 | 38.8 |
| r3_08c_upper_nozzle_holder_x1.stl | 1 | 40.5 x 92.1 x 20 | xface | 19.7 | 11.3 |
| r3_08d_upper_arm_x1.stl | 1 | 48 x 162 x 40 | upside | 200.1 | 114.4 |
| r3_08e_x_nut_tower_x1.stl | 1 | 18 x 18 x 28 | yfront | 3.3 | 1.9 |
| r3_09_lower_underpass_arm_x1.stl | 1 | 121 x 154.5 x 20 | xface | 36.8 | 21.0 |
| r3_08f_spool_cradle_x1.stl | 1 | 48 x 52 x 64.5 | flat | 29.4 | 16.8 |
| r3_09b_rear_abs_pulley_x2.stl | 2 | 22 x 22 x 7 | flat | 2.2 | 1.3 |
| r3_09d_ceramic_retainer_flange_x2.stl | 2 | 26 x 26 x 1.8 | flat | 0.7 | 0.4 |
| r3_10_worm_takeup_bracket_x1.stl | 1 | 44 x 60 x 12.2 | yrear | 16.9 | 9.7 |
| r3_11_power_box_base_x1.stl | 1 | 86.3 x 104.2 x 47 | yfront | 60.5 | 34.6 |
| r3_12_power_box_lid_x1.stl | 1 | 88.6 x 68.6 x 21.5 | yrear | 19.8 | 11.4 |
| r3_13_logic_box_base_x1.stl | 1 | 86.3 x 105.8 x 33 | yfront | 47.5 | 27.2 |
| r3_14_logic_box_lid_x1.stl | 1 | 88.6 x 68.6 x 9 | yrear | 19.0 | 10.9 |
| r3_15a_uno_enclosure_base_x1.stl | 1 | 104.6 x 81.6 x 43 | flat | 62.1 | 35.5 |
| r3_15b_uno_enclosure_lid_x1.stl | 1 | 104.6 x 81.6 x 13.5 | upside | 25.4 | 14.5 |

## Wire cut lengths (twist take-up and pad stubs included; add about 6 mm per end for strip and ring lug; Wago ends include the 11 mm insertion)
| conductor | mm | in |
|---|---|---|
| DROK + terminal -> resistor lug (front) | 259 | 10.20 |
| Resistor lug (rear) -> Power Board HV-in pad | 118 | 4.64 |
| DROK - terminal -> Power Board GND pad | 279 | 10.99 |
| Logic gate (TC4420 OUT) -> Power gate pad | 117 | 4.60 |
| Logic GND -> Power source/GND pad | 117 | 4.60 |
| Power sense + -> Logic divider + | 66 | 2.60 |
| Power sense - -> Logic divider - | 66 | 2.60 |
| Power spark + (red) -> workpiece clamp | 631 | 24.86 |
| Power spark - (black) -> upper wire guide | 571 | 22.49 |
| 12 V supply + -> Wago +12 V (supply port) | 74 | 2.91 |
| 12 V supply GND -> Wago GND (supply port) | 74 | 2.91 |
| Wago +12 V -> Logic Board 12 V+ | 538 | 21.20 |
| Wago GND -> Logic Board GND | 538 | 21.20 |
| Wago +12 V -> CNC Shield V3 + terminal | 117 | 4.60 |
| Wago GND -> CNC Shield V3 - terminal | 117 | 4.60 |
| Wago +12 V -> pump + | 226 | 8.89 |
| Wago GND -> pump - | 226 | 8.89 |
| Wago +12 V -> worm motor + | 669 | 26.35 |
| Wago GND -> worm motor - | 669 | 26.35 |
| X stepper cable (Shield X header -> motor) | 234 | 9.23 |
| Y stepper cable (Shield Y header -> motor) | 595 | 23.43 |

## Motor mount upgrade (replaces the old 03_nema17_end_mount_x2.stl, now unused)
- r3_03y: 8 mm motor plate, foot on the front cross bar (2 M3 into the front T-slot), leg on the left Y rail (2 M3 into its left T-slot). Closest real clearances (sampled, over 5 extreme poses): carY 26.5 mm, front-left corner plate 0.2 mm (0.5 mm lifted foot), railY 4 mm.
- r3_03x: 8 mm motor plate, rear leg (2 M3 into the beam rear T-slot, Z 138) and bottom leg (2 M3 into the beam bottom T-slot, Y 330). railX 4 mm, T-plates 6 mm, carX 15.8 mm.
- r3_15a fix: bench-screw bore ceilings are now 45 deg cones and the USB-B window roof is a pointed 45 deg arch, so the slicer finds no flat bridges.
- Audits after the change: see below, all still 0.000 mm3.

## Slicer fix: long bridging on r3_05 (Dec 23 2026)
- Cause: the Tr8x2 flange clearance notch was a rectangular slot (23 x 4 x 6 mm, through the plate) whose flat ceiling printed as a 22 mm bridge in yfront orientation. The Rev 3 carriage r3_08 had the same notch (24 mm bridge).
- Fix (build_rev3.py `flange_pocket_y` / `flange_pocket_x`): the slot is now a R11.3 flange scallop plus a 45 deg conical roof, so there is no flat ceiling. Both parts stay watertight, 1 body, 0 overhang flags. Remaining slicer islands on r3_05 are only the ceilings of the horizontal Ø2.5 to Ø3.4 screw holes (short side 1.2 mm max).
- Plate isos: plate1_isos.png, plate2_isos.png, one-bed layouts inside them.

## Box bracket upgrade (lowered enclosures, Dec 23 2026)
- Boxes (r3_13 Logic, r3_11 Power): world Z 85.2 to 142.8 for the box body (cavity Z 88 to 140), Z 79.7 to 148.3 including the lugs, bracket plate Z 62 to 148. Back walls flush at Y 340 (rear faces of col_L, col_R, beam). Both boxes were shifted X -6 from the old layout so the Power wing (X to 258.5) clears p04_X (X 260) and the Logic wing (X from 37.5) clears the p03_X rear leg (X 36). Spool riser/slab moved the same 6 mm to X 144.2 to 153.4 (spool axle X 148.8).
- Bracket shape: wing (on the beam rear face, Z 126 to 148) + strap + stem (on the column rear face, Z 62 to 86.5), all 5 mm thick, Y 340 to 345, outside the board footprint. Heads face the rear (+Y) and are reachable with a 2.5 mm Allen key (nearest box geometry 8.25 mm from the Z 80 axis).
- Logic (r3_13): beam M3 at X 43.0 and 53.5, Z 138. Column L M3 at X 72, Z 68 and Z 80 (T-nuts in col_L rear slot).
- Power (r3_11): beam M3 at X 244.0 and 254.5, Z 138. Column R M3 at X 228, Z 68 and Z 80 (T-nuts in col_R rear slot).
- Closest clearances (sampled): Logic box to p03_X 1.5 mm, Power box to p04_X 1.5 mm, both boxes to tplr_bot_L/R 2.0 mm, to railX 4.0 mm, to carX 2.7 mm, to the spool riser r3_17b 0.9 mm (superseded: no rear spool riser any more). Lugs are 7 mm so their bottoms (Z 141.3) clear the beam bolt heads (Z 140.75). RX24 resistor and DROK PSU are not within the 12 closest parts.
- Cables rerouted in the new box frame (BOX_SHIFT -6, -10, -24); U-slots and lid teeth kept. Cut lengths changed: Resistor lug (rear) to Power Board HV-in pad: 153 -> 118; DROK - terminal to Power Board GND pad: 288 -> 279; Power spark + (red) to workpiece clamp: 615 -> 631; Power spark - (black) to upper wire guide: 555 -> 571; Wago +12 V to Logic Board 12 V+: 509 -> 538; Wago GND to Logic Board GND: 509 -> 538.
- Renders: plate1_isos.png now shows 6 pieces (no T-plates), rear_enclosures_tbracket.png shows the bracket.

## Audits (all pass)
- audit_rev3.py plate and small: nominal, 4 extremes, 101-pose grid: 0.000 mm3 real overlaps.
- audit_cables.py: nominal, extremes, 101-pose grid: 0 cable overlaps, 0 taut cables. Tightest cable to part gap 0.05 mm is the nominal strand envelope against the lid tooth tips (they are meant to clamp).
- audit_wire.py (105 poses x spool fill and axial cases): 0 overlaps of the supply wire with any part, plumb 0.000 deg, carriage wire X and Y error 0.000 mm. Entry onto F3: vertical descent 9.1 deg (empty) to 5.3 deg (full 48 mm spool), 3.5 deg (full 60 mm spool); horizontal fleet 5.6 deg worst case over +-16 mm of spool width. Wire gaps (48 mm / 60 mm spool): lead screw 16.9 / 12.2 mm, nut flange 10.3 / 5.9 mm, nut tower 7.6 / 3.3 mm, cradle 1.6 mm, channel walls 0.8 mm, r3_10 3.0 / 2.6 mm.

## Notes
- Wago nut size follows the designer's figure of about 30 x 18 x 8.5 mm. Check against the real nuts before gluing.
- The single M5 on the spool riser relies on the flat slab pressed on the beam rear face for torque; add a second screw into the beam top if the spool feels loose.

## Rev 3.3g update (open-air anti-backlash nuts)
- Both 3-piece brass Tr8x2 nuts (22 mm flange, barrel, spring, preload nut, 25 mm stack) hang in open air off the outer face of their tower. Modeled in scene_rev3.py with the 4 M3 flange bolts per axis (heads on the back of the tower wall).
- r3_05b moved forward 19 mm (foot holes on the front MGN12H bolts, Y = cy-10). Wall Y cy-22..cy-16 with lip down to Z 34. Foot: two outer ears + top strap above Z 42.4, foot top Z 46. Print 18.0 x 23.0 x 25.8, 3.34 cm3.
- r3_08e flipped 180 deg and moved (foot holes on the right MGN12H bolts, X = XC+10). Wall X 166..172 with lip down to Z 162. Same ear + strap design, foot top Z 174. Print 23.0 x 18.0 x 28.0, 4.20 cm3.
- r3_05: flange pocket removed, whole front trimmed to Y = cy-22, lip pocket + 6.4 mm access channels (floor Z 36.2) with 45 deg closing ramps. Print 85.0 x 66.7 x 46.0, 75.73 cm3.
- r3_08: flange pocket and XC+9 pilots removed, right edge notched to X = XC+22, lip pocket + channels (floor Z 164.2). Print 57 x 124 x 48, 66.50 cm3.
- r3_08f: pointed-arch portal in the right cheek over the flipped r3_08e. Print 48 x 52 x 64.5, 25.81 cm3.
- Motor mounts r3_03x/r3_03y and end block r3_04y unchanged.
- Audits: plate nominal/extremes/grid 0 overlaps; small grid 0; cables grid 0 overlaps, 0 taut; wire 105 poses 0 overlaps, plumb 0.000.

## Rev 3.3h (Option A: 3-bolt Top/Left/Right, solid plates)
- r3_05: lip pocket, 45 deg ramps and rear bolt-head channels removed; only the front trim to Y = cy - 22 remains; saddle plate Z 33..39 solid.
- r3_08: lip pocket and rear bolt-head channels removed; only the right-edge notch to X = XC + 22 remains; saddle plate Z 161..167 solid.
- r3_05b: solid L-bracket, wall Y cy-22..cy-16, X -3.5..22.3, Z 39..58; solid foot Y cy-16..cy-4, Z 39..42; 3 flange holes Top (10, 53), Left (2, 45), Right (18, 45); dia 9 bore. Added: dia 9 screw groove through the foot top (lead screw dia 8 reaches Z 41, below the Z 42 foot top), 1.5 mm floor left. Prints xface_r (X-max face on bed) with teardrops toward -X.
- r3_08e: solid L-bracket, wall X 166..172, Y YB-14..YB+14, Z 167..186; solid foot X 154..166, Z 167..170; 3 flange holes Top (YB, 181), Left (YB-8, 173), Right (YB+8, 173), teardrop toward +Y. Added: dia 9 screw groove through the foot top, 1.5 mm floor left.
- r3_08f: right cheek portal roof start raised from Z 185.8 to 186.5 (apex 200.8 to 201.5) so it clears r3_08e by 1.0 mm.
- scene_rev3.py: 3 M3x10 flange bolts per axis (Top/Left/Right).
- Backups of the pre-3.3h files: _bk_pre33h/.

## Rev 3.4 (Dec 24 2026): Y axis Option 2, square resistor, 5840-31ZY take-up, 12 V post bay, 2.75 PCB pilots
Backups of Rev 3.3h: _prev_rev33h/ and _prev_rev33h_pre_takeup/.
- Y axis moved to bar_R (railY X 284..296), Y motor rear-right (motY Y 352..400), passive 608 roller leg r3_06 on bar_L. r3_03y, r3_04y, r3_06, r3_07 reused as-is. r3_05 and r3_05b mirrored left-right (new STLs). the print coordinator's r3_05b Rev 3.3i STLs in ../rev3_plate1 were left intact (byte-identical to a regeneration); mirrored 3.3i copies are ../rev3_plate1/r3_05b_rev34_mirrored_y_nut_bracket_x1.stl and _xy1006.stl (print xface).
- 50 W RX24 resistor square (0 deg) at the rear-left corner of bar_Rr, X -35..37; new r3_16_resistor_clip_x1.stl holds it with one M3 screw + T-nut at (45, 330) in the bar top slot.
- r3_10 redesigned for the 5840-31ZY dual-shaft worm gearmotor (4 x M4 on 40 x 28 pattern, hex nut pockets on +X face), prints xface_r. Wire-fan relief added.
- r3_15a / r3_15b extended on the -X side (to X -80) with a 12 V dual-post bay: two M3x20 studs 24 mm apart (dia 3.3 holes, hex nut traps AF 5.7 recessed under the floor), full-height divider, raised +12V / GND labels.
- PCB standoff blind pilots in r3_15a (Uno, 4 holes, 6.0 deep) and r3_11 / r3_13 (4 holes each, 9.6 deep) are dia 2.75 for M3x4 self-threading bolts. Lid screw pilots stay 2.6.
- Changed STLs: r3_05, r3_05b, r3_10, r3_11, r3_13, r3_15a, r3_15b. New: r3_16. Unchanged: r3_03y, r3_04y, r3_06, r3_07.
- Audits: plate nominal/extremes/grid and small grid 0 real overlaps (kerf pairs 1 expected); cable grid 0 overlaps, 0 taut; wire overlaps none.
- Still in the model: the Wagos (w221*) and the 12 V leads that end at them; they were not removed or rerouted to the post bay.

## Rev 3.5 (Dec 24 2026): upright 5840-31ZY, lower roller wire capture, tapered r3_08d nose, cradle dowels
Backup of Rev 3.4: _prev_rev34/.
- 5840-31ZY rotated -90 deg about X so the motor cylinder points straight up (Z 188..250). Shaft axis stays along X at (TK_Y 267.2, TK_Z 150); +X shaft carries the spool, -X shaft is the manual knob. r3_10 rebuilt: plate Y 240..292, Z 123..188, 4 x M4 at Y TK_Y +-14, Z TK_Z -11 and +29, nut pockets on +X; top flange cut back to Y 287.3 because the upright gearbox top reaches Y 286.9; supply-wire fan relief kept. r3_08d gets a side notch in its left wall X 124..135.8, Y 250.2..284.2 through the full height, with a 45 deg ramp at the front end for the yrear print. Cylinder to notch wall clearance 1.7 mm; remaining wall beside the wire channel 3.9 mm.
- r3_09d: cheek lip over the ceramic outer race, ID r 11.5 (0.5 mm radial clearance over the 11.0 OD), reaching 3.0 mm inward from each flange, leaving a 1.0 mm wire channel X 149.5..150.5. Wire gap to lips 0.4 mm. r3_09 unchanged.
- r3_08d: front nose trimmed from Y 130 to Y 179.5; side profile tapers from full height (Z 228) at Y 222 to Z 206 at the nose, rounded nose R 6. Volume 200087 to 130140 mm3 (-69947 mm3, -35.0 percent). Prints yrear (rear face on bed); nozzle and take-up pilots changed to teardrops toward -Y. 3 small island flags at the ends of the hanger Y-holes.
- Dowels: r3_08f gets two dia 9.5 bosses (clipped to Y 300..306.6) on the front tabs, and r3_08 / r3_08f get dia 5.12 bores at (XC +-13, Y 303.5) for 4.99 x 16 mm dowels. Bore runs from boss top Z 178 to blind bottom Z 162 (16.0 mm), 1.0 mm floor above the MGN12H. Gaps: dowel to M3 cradle screw 1.08, to tie screw 1.25.
- Changed STLs: r3_08, r3_08d, r3_08f, r3_09d, r3_10.
- Audits: plate and small nominal/extremes/grid 0 real overlaps (kerf pair 1 expected); cable grid 0 overlaps, 0 taut; wire overlaps none.

## Rev 3.5b (Dec 24 2026): Uno enclosure fixes (r3_15a base, r3_15b lid)
Archived previous STLs: _archive/r3_15a_uno_enclosure_base_x1_rev35_pre_uno_fix.stl, _archive/r3_15b_uno_enclosure_lid_x1_rev35_pre_uno_fix.stl (plus rev33_parts_pre_uno_fix.py, MANIFEST_pre_uno_fix.md).
- USB-B windows (bay outer -X wall and partition wall): recentred on the real USB-B centre, world Y 403.4 (board y 38.1); opening 18.0 mm wide (Y 394.4..412.4), sill Z 4.5, straight sides to Z 21.0, 45 deg gable apex Z 30.0. A 16 x 14 mm plug overmold centred at Z 13.05 clears with 0 intersection; the same plug grown by 1.0 mm per side also clears (0.01 mm3 touch at the gable start). The old a- partition slot (12 V pair) and its clamp block were removed because the clamp block intruded into the plug path; the shield 12 V pair now passes over the divider (top Z 35.2).
- 12 V posts: Y 364.0 (+12V) and Y 420.0 (GND), 56.0 mm apart (was 24), X -64.5. Centre to inner bay wall (Y 354.0 / 430.0) 10.0 mm. Hex nut traps replaced by bottom counterbores dia 6.2 x 4.2 deep (roof Z -0.8) for M3 SHCS heads (5.5 x 3.0, head recessed 1.2 mm above the bottom face), 3.3 through bore, pad top Z 2.2, 3.0 mm solid ABS between counterbore roof and pad top.
- Big holes in the bay: the Rev 3.4 dia 8.2 cuts that removed the old left lid-screw lugs at (-53.3, 355.2) and (-53.3, 428.8) went through the full height and left two open holes at the bay ends. Removed; the blind bench-screw bores of those old lugs are filled so no sealed voids remain. Bay floor is solid except the two post bores. Bay footprint unchanged: X -80..-51.3, Y 351.2..432.8.
- 12 V cable exit: open-top U-slot in the bay -X wall, Y 368.0..387.0 (19.0 wide), floor Z 37.0 (9.0 below rim Z 46.0); lid tooth closes it to Z 41.5 (4.5 mm opening).
- Walls raised 8 mm: rim Z 38 -> 46, lid inner ceiling Z 46.0, lid top Z 49.0. Gap above A4988 heatsink top (~35.3) about 10.7 mm.
- Stepper exits: the two front-wall slots removed. One open-top U-slot on the +X wall (end-stop side), Y 395.3..407.25 (12.0 wide), floor Z 38.0 (8.0 deep), lid tooth bottom Z 43.0. Two dia 3.0 zip-tie holes through the +X wall at Y 392.8 and 409.8, Z 41.0.
- Uno standoff pilots unchanged: 4 holes dia 2.75, 0.00 mm from official positions.
- Build check: both PASS (watertight, 1 body, 0 overhang flags). r3_15a print 127.3 x 81.6 x 51.0; r3_15b print 130.3 x 87.6 x 9.0.

## Rev 3.5c (Dec 24 2026): M3 captive-nut slots where the U-table bolts to the Y carriage legs
Backups: _archive/r3_05_y_left_riser_bridge_x1_rev35_pre_captive_nut.stl, _archive/r3_06_y_right_roller_yoke_riser_bridge_x1_rev35_pre_captive_nut.stl, _archive/build_rev3_pre_captive_nut.py, _archive/MANIFEST_pre_captive_nut.md, _archive/page_rev35_pre_captive_nut.tsx.
- Joint: the yellow U-table r3_07 (Z 33..41) is bolted up into the bottom of the orange carriage legs, 2 M3 per side. r3_05 leg on the right (bar_R side, X 236.8..243.8, bolts X 240.3) and r3_06 leg on the left (bar_L side, X 56.2..63.2, bolts X 59.7); bolts at Y CY0 -16 and CY0 +16 (142.75, 174.75). Table holes dia 3.4 with dia 6.5 x 2.0 counterbores from below.
- Old: dia 2.6 blind pilots (M3T) from Z 41 to 54, bolts threading into plastic. Replaced on both parts.
- New side-entry captive-nut slot at each bolt: 5.75 wide across flats (Y) for the measured 5.43 AF nut, 2.80 high, Z 44.0..46.8, so 3.0 mm of solid ABS between the leg bottom Z 41.0 and the slot floor. Dia 3.3 clearance bore on the bolt axis from Z 40.5 up to a blind top at Z 58.0 (tip clearance above the nut).
- Entry: the INBOARD face of each leg (facing the workpiece; X 63.2 on the left, X 236.8 on the right). The leg is only 7.0 mm thick in X and the nut is 6.27 across corners, so a closed end needs more material outboard: a 2.5 mm pad is added on the outboard (tank) face of each leg, Z 41..52, full leg length in Y. The slot ends at the original outboard leg face (closed-end wall 2.5). Pad to tank inner wall gap 0.93 mm at every Y position; rim gap unchanged 0.2 mm; blank gap unchanged 1.5 mm.
- Bolt: M3 x 20 from below. Socket head seats on the counterbore shoulder Z 35.0. Stack: 6.0 table above shoulder + 3.0 leg wall + 2.4 nut = 11.4, so 8.6 mm of bolt passes the nut (tip Z 55.0). Bore top Z 58.0 leaves 3.0 mm beyond the tip; nothing else is above (leg solid up to Z 106). Head 3.0 tall protrudes 1.0 below the table bottom Z 33 (open space, tank floor Z 0.57).
- Print: both still yfront (Y-min face on bed). Slot roof in print spans the 2.80 slot height, no supports. Build check PASS both (watertight, 1 body, 0 overhang flags). Volumes 77.08 -> 78.02 cm3 (r3_05), 120.12 -> 121.44 cm3 (r3_06).
- Changed STLs: r3_05, r3_06 only. r3_07 unchanged. r3_15a / r3_15b not touched.

## Rev 3.5c (Dec 24 2026): stepper exit moved to the far +Y wall
Archived Rev 3.5b: _archive/r3_15a_uno_enclosure_base_x1_rev35b_plusx.stl, _archive/r3_15b_uno_enclosure_lid_x1_rev35b_plusx.stl, _archive/rev33_parts_rev35b_plusx.py, _archive/MANIFEST_rev35b_plusx.md.
- the designer's photo shows the X and Y drivers and their 4-pin motor headers along the far +Y edge of the shield, so the stepper exit belongs on the +Y wall, not +X.
- +X (end-stop side) wall: stepper U-slot and both zip-tie holes removed; wall solid.
- +Y (far) wall: one open-top U-slot, X -0.5..11.5 (12.0 wide), centred X 5.5, floor Z 37.95 (8.0 below rim Z 46.0). Lid tooth bottom Z 43.05 (about 5.1 mm open with lid on). Two dia 3.0 zip-tie holes through the +Y wall at X -3.0 and 14.0, Z 41.0.
- Frame clearance: base to 12 V 2 A supply (s12) 4.84 mm, no overlap.
- Build check: both PASS, watertight, 1 body. r3_15a print 127.3 x 81.6 x 51.0; r3_15b print 130.3 x 87.6 x 9.0.

## Rev 3.5d (Dec 24 2026): captive-nut slots tightened to 5.60 wide
Backups of the 5.75 slot version: _archive/r3_05_y_left_riser_bridge_x1_rev35c_575slot.stl, _archive/r3_06_y_right_roller_yoke_riser_bridge_x1_rev35c_575slot.stl, _archive/build_rev3_rev35c_575slot.py, _archive/MANIFEST_rev35c_575slot.md, _archive/page_rev35c_575slot.tsx.
- All four side-entry M3 captive-nut slots (2 in r3_05, 2 in r3_06) narrowed from 5.75 to 5.60 across flats (the designer's M3 nut 5.43 AF, so 0.17 total side clearance). build_rev3.py CN_AF = 5.60.
- Unchanged: slot height 2.80 (Z 44.0..46.8), 3.0 mm wall below the slot, dia 3.3 bore to Z 58.0, inboard entry, 2.5 mm closed-end pad on the tank side, M3 x 20 stack (8.6 mm past the nut, tip 3.0 below the bore top).
- Check: both PASS (watertight, consistent winding, 1 body, 0 overhang flags). Modelled 5.43 nut fits centred in every slot with zero overlap; M3 x 20 bolt zero overlap with leg and table. No overlaps with table, tank, rim or blank. Difference from the 5.75 version is only the slot side walls (+5.9 mm3 per part).
- Print size: r3_05 85.0 x 66.7 x 46.0, 78.021 cm3; r3_06 110.0 x 70.4 x 60.0, 121.451 cm3.
- Changed STLs: r3_05, r3_06 only. r3_15a / r3_15b not touched.

## Rev 3.5e (Dec 24 2026): X-Gantry review fixes (r3_10 mount, r3_08d nose, r3_08c solid single nozzle)
Backups: _archive/r3_08_moving_c_frame_carriage_x1_rev35d_pre_xgantry_fix.stl, _archive/r3_08c_upper_nozzle_holder_x1_rev35d_pre_xgantry_fix.stl, _archive/r3_08d_upper_arm_x1_rev35d_pre_xgantry_fix.stl, _archive/r3_10_worm_takeup_bracket_x1_rev35d_pre_xgantry_fix.stl, _archive/build_rev3_rev35d_pre_xgantry_fix.py, _archive/MANIFEST_rev35d_pre_xgantry_fix.md, _archive/viewer_scene_rev35d_pre_xgantry_fix.json, _archive/xgantry_page_rev35d_pre_xgantry_fix.tsx, _archive/wire_edm_rev35_x_gantry_viewer_rev35d_pre_xgantry_fix.html, _archive/master_page_rev35d_pre_xgantry_fix.tsx.
- r3_10: the thin top lip (X 110..139.6, Y 287.3..292, Z 182..188, which was screwed up into r3_08d) is removed. New 7.5 mm thick mounting foot on the +X side of the side plate, X 134..158.5, Y 284.5..292, Z 172.5..183.5, flush on the r3_08 hanger front face (Y 292), with a 45 deg gusset under it (X 144.5..152, down to Z 165, 1.0 above the take-up spool top Z 164). 2 x M3 x 20 through bolts at X 146.0 / 154.5, Z 178 (teardrop for print), through the foot and the 8 mm hanger plate, M3 nuts on the hanger back face (Y 300). Bolt stack 7.5 + 8.0 + 2.4 = 17.9, tip 2.1 past the nut. The 4 motor holes stay dia 4.3 on the 40 x 28 pattern; the hex nut pockets (AF 7.4) are now round dia 8.4 x 2.5 counterbores on the +X face for M4 button heads. Print orientation changed from xface_r to xface (X-min face on bed). Print size 52.0 x 65.0 x 24.5, 17.99 cm3 (was 52.0 x 65.0 x 29.6, 16.84 cm3).
- r3_08: 2 x dia 3.4 through holes in the hanger plate at X 146.0 / 154.5, Z 178 for the r3_10 foot bolts (through bolts, no captive nuts, since the back face is open). Volume 67.41 cm3 (was 67.57).
- r3_08d: old vertical r3_10 screw holes (X 129 / 134, Y 288) removed. Front nose: the rounded nose that bulged up to Z 206.9 above the taper line is replaced by one straight taper from (Y 179.5, Z 200) to (Y 222, Z 228). Volume 129.46 cm3 (was 130.14).
- r3_08c: had two MK8 nozzle bosses, the upper guide nozzle (G_LEDGE_Z) and the lower power-feed nozzle (LEDGE_Z, tip Z 95), plus two side-open weight-saving pockets in the stem (Z 104..134 and Z 150..176). Upper guide boss removed, pockets filled: solid stem with the single power-feed MK8 nozzle and the F3 pulley. Volume 22.62 cm3 (was 19.70). r3_09 carries the lower guides (608-2RS ceramic bearing and rear pulley), not a second nozzle.
- Check: all four watertight, consistent winding, 1 body, 0 overhang flags. Full 198-item scene: no overlaps for p08, p08c, p08d, p10 or the 2 new bolts and nuts. Closest: r3_10 to cradle tie screw head 0.47, foot nut to r3_08f 0.73, r3_10 to spool 1.0, r3_10 to r3_09 0.4.
- Changed STLs: r3_08, r3_08c, r3_08d, r3_10 only. r3_05, r3_06, r3_15a, r3_15b and the captive-nut coupon unchanged (md5 verified).
- Viewers: standalone X-Gantry page and shareable HTML updated (upper guide nozzle removed, new r3_10 bolts + nuts group added, specs updated); master assembly page updated for p08, p08c, p08d, p10 only (its nozzle_guide hardware mesh is still drawn).

## Rev 3.5f (Dec 24 2026): Y and X leadscrew nut brackets r3_05b and r3_08e
Archived before this change (suffix _rev35e_pre_nut_brackets): _archive/r3_05b_y_nut_tower_x1_rev35e_pre_nut_brackets.stl, _archive/r3_08e_x_nut_tower_x1_rev35e_pre_nut_brackets.stl, _archive/build_rev3_rev35e_pre_nut_brackets.py, _archive/MANIFEST_rev35e_pre_nut_brackets.md, plus the viewer copies _archive/xgantry_page_rev35e_pre_nut_brackets.tsx, _archive/master_page_rev35e_pre_nut_brackets.tsx, _archive/wire_edm_rev35_x_gantry_viewer_rev35e_pre_nut_brackets.html.
- Starting state: the canonical r3_05b in rev3 was still the Rev 3.3h geometry (dia 3.4 flange holes, teardrop bore), mirrored in Rev 3.4. The Rev 3.3i Y bracket (dia 6.2 x 3.0 counterbores from the rear face, 2.6 pilots, 1.0 mm 45 deg gusset) only existed as ../rev3_plate1/r3_05b_rev33i_y_nut_bracket_x1.stl and the Rev 3.4 mirrored copy. r3_08e was Rev 3.3h.
- Measured minimum solid wall, central dia 9.0 bore to the flange bolt holes:
  - Rev 3.3i counterbore zone: 0.40 mm to each of the 3 counterbores (bolt circle radius 8.0 - bore r 4.5 - counterbore r 3.1). Nut-side web: 2.20 mm to Top and Right pilots, 0.34 mm from the teardrop apex to the Left pilot.
  - Canonical Rev 3.3h r3_05b: teardrop bore broke into the Left dia 3.4 hole (0.00 mm), Right 1.10, Top 1.80.
  - Canonical Rev 3.3h r3_08e: teardrop bore broke into the Right dia 3.4 hole (0.00 mm), Left 1.10, Top 1.80.
- Change on BOTH brackets: centre bore made round dia 9.0 through the wall (no teardrop); all 5 M3 holes are 2.6 mm pilots to be drilled out to 3.2 mm, as on Rev 3.3i; the dia 6.2 counterbores are NOT carried over, because a head-sized counterbore on this 8.0 mm bolt circle cannot leave more than about 0.75 mm of wall (bolt circle is fixed by the brass flange). Flange bolt heads therefore sit proud on the rear face; use M3 x 10 (4.0 mm of thread past the 6.0 mm wall, flange is 3.5 mm thick). M3 x 8 would engage only 2.0 mm.
- Wall after, both brackets: 2.20 mm bore to each 2.6 pilot; 1.90 mm after drilling to 3.2; 1.80 mm if opened to 3.4.
- Inside wall/foot corner: concave R1.0 fillet along the corner (r3_05b Y cy-16 / Z 42, r3_08e X 166 / Z 170), replacing the 3.3i 45 deg gusset and its square cut ends around the screw groove. The fillet is relieved by a dia 6.6 cylinder around the Left and Right flange bolt axes, because the proud heads (dia 5.5) start only 0.25 mm above the foot top. Head overlap with the bracket: 0 for M3 socket heads (dia 5.5) and button heads (dia 5.7).
- Print: r3_05b 18.0 x 19.0 x 25.8 mm, 3.28 cm3, xface (X-min face on bed, upright), nominal 100 %. r3_08e 19.0 x 18.0 x 28.0 mm, 3.61 cm3, yfront (Y-min face on bed, upright), nominal 100 %. Both watertight, consistent winding, 1 body, 0 overhang flags, bed contact 150 mm2 each.
- Assembly: r3_05 and r3_08 unchanged and need no modification. Bracket faces still flush with the carriage faces and the brass flange faces. Leadscrew (dia 8) to bore clearance 0.5 mm radial; r3_08e to r3_08f portal 1.0 mm. Only scene overlap is the modelled dia 3.0 bolt shank inside the 2.6 pilot, which clears once the pilots are drilled to 3.2.
- Changed STLs: r3_05b, r3_08e only. All other STLs md5-identical to before.
- Viewers: standalone X-Gantry page and shareable HTML updated with the new r3_08e mesh and specs; master assembly page updated for p05b and p08e only (META.wires = []).

## Rev 3.6b (Dec 24 2026): rounded noses on r3_08d upper arm and r3_08c lower nozzle boss
Archived before this change (suffix `_rev36_pre_rev36b`): `build_rev3.py`, `MANIFEST.md`, `r3_08d_upper_arm_x1.stl`, `r3_08c_upper_nozzle_holder_x1.stl`, `wire_edm_rev35_x_gantry_viewer.html`, plus the Rev 3.6 page sources `xgantry_page_rev36_pre_rev36b.tsx` and `master_page_rev36_pre_rev36b.tsx`.

- **r3_08d upper arm:** ellipsoidal dome nose cut by intersection only (material removed, nothing added). Ellipsoid centre (X 150, Y 189.0, Z 188.0), semi-axes X 12.0, Y 9.5, Z 17.15. Tip stays at Y 179.5. The dome leaves the bottom front edge vertically and blends tangent into the top taper near (Y 185.7, Z 204.1). Everything behind Y 189.0 is unchanged. Volume 128072.0 to 126668.6 mm3 (-1403.4 mm3, -1.10 %). Print size unchanged 48.0 x 40.0 x 112.5, yrear, support-free (dome is at the top of the print). Min wall ahead of the 4 nozzle-holder captive-nut slots (front edge Y 191.1) is 2.10 mm (was 3.20 mm at the side mouth); min wall around the 3.3 mm bolt bores 3.35 mm, unchanged.
- **Bottom seat caveat:** the dome rounds the bottom front corners of r3_08d, so the r3_08c seating contact drops from 535.20 to 520.11 mm2 (-15.09 mm2, -2.8 %), all at the two front corners (left: fork cheek X 140..147.6, Y 179.5..183.75, 12.45 mm2; right: X 157.36..160, Y 181.5..183.75, 2.64 mm2). The remaining bottom face stays flat at Z 188.0. Keeping those corners would put square corners back into the top view, so the rounded outline was kept.
- **r3_08c nozzle holder:** per the designer's clarification, only the lower nozzle boss (Z 95.9..101.5) is rounded; stem, fork cheek and top plate are untouched (0 change above Z 101.5). Plan-only rounding by a vertical elliptic cylinder, centre (X 150, Y 172.0), semi-axes X 12.0, Y 8.0, tip stays at Y 164.0. Volume 22922.6 to 22803.7 mm3 (-118.9 mm3, -0.52 %). Print size unchanged 43.5 x 92.1 x 20.0, xface. rx 12.0 keeps the bed-side curve within 45 deg in the xface print; no new steep faces versus Rev 3.6. Front wall unchanged: 2.60 mm around the 6.8 mm M6 bore, 1.785 mm at the hex pocket front (same as Rev 3.6). Top and bottom boss faces stay flat; the front centre stays at Y 164.0, so the flat around the M6 shank is unchanged there (corner flats trimmed only).
- Checks: both STLs watertight, consistent winding, single body, build overhang check clean. p08c and p08d have 0 overlaps with the 195-item scene; 34 fastener/nut/dowel solids, 0 collisions. No material added on either part.
- Viewers: standalone X-Gantry page, offline HTML, and master assembly page updated with the new p08c and p08d meshes (META.wires = []).
- Changed STLs: r3_08c, r3_08d only.
- Preview: `_rev36b/rev36b_rounded_noses.png`.

## Rev 3.6c (Dec 24 2026): smooth rounded top on r3_08d upper arm
Archived before this change (suffix `_rev36b_pre_rev36c`): `_archive/build_rev3_rev36b_pre_rev36c.py`, `_archive/MANIFEST_rev36b_pre_rev36c.md`, `_archive/r3_08d_upper_arm_x1_rev36b_pre_rev36c.stl`, `_archive/wire_edm_rev35_x_gantry_viewer_rev36b_pre_rev36c.html`.

- **r3_08d only.** r3_08c is untouched (md5 `2e59d49eedd9100b989b33cb318e5580`).
- Behind the Rev 3.6b ellipsoidal nose (Y >= 189.0), the top is a continuous rounded cross-section. It starts as the dome equator and morphs into a rounded arch, with the crown following a smooth curve that stays under the previous top and ends at Z 227.95. The nose blend leaves Y 189 with zero slope, so the ellipsoid flows into the rounded spine without a crease.
- Plan convex corners are rounded R3, including the shoulder and the outer flange corners. The rear mating-face corners stay square so the yrear print does not gain rearward-facing overhangs, and the rear face stays flat at Y 292.0 from X 126 to 174. The left notch rear concave corner is rounded R3. The notch top rim is filleted R3.2, tangent to the sloped top.
- The right flange concave corner at (X 170, Y 284) is still a vertical corner. Rounding it through the full height leaves a rearward-facing wall, which is a new steep overhang in the yrear print, so it was left square.
- Material removed only: volume 126668.6 to 121463.3 mm3 (-5205.3 mm3). Added volume 0. Engineering bounds X 126..174, Y 179.5..292.0, Z 188.0..227.95. Print size 48.0 x 39.95 x 112.5, yrear.
- Walls: min wall ahead of the 4 nose captive-nut slots 2.02 mm; wall above the nose slot roofs 4.85 mm; wall around the 3.3 mm nose bolt bores 3.18 mm; wall above the rear captive-nut slot roofs 3.49 mm.
- Checks: watertight, consistent winding, single body. Overhang flags []. Steep downward face area above the bed 391.7 mm2, below the Rev 3.6b value 401.9 mm2. Rear mating face flat at Y 292.0. r3_08c seating contact unchanged at 520.11 mm2. p08d has 0 overlaps in the scene and 0 overlaps with fastener groups.
- Viewers: standalone X-Gantry page, master assembly page (META.wires = []), and offline HTML updated. Viewer meshes of p08d are simplified to 0.5 mm for page size; the STL is the full mesh.
- Preview: `_rev36c/rev36c_r3_08d_smooth.png`.
- Changed STL: r3_08d only.

## Rev 3.6d (Dec 24 2026): r3_10 wide vertical mount on r3_08, slide-in 2020 M3 T-nut slots on r3_07
Archived before this change (suffix `_rev36c_pre_rev36d`) in `_archive/`: `build_rev3.py`, `scene_rev3.py`, `MANIFEST.md`, `wire_edm_rev35_x_gantry_viewer.html`, `r3_07_stationary_u_table_x1.stl`, `r3_07b_edge_clamp_bar_x2.stl`, `r3_08_moving_c_frame_carriage_x1.stl`, `r3_09_lower_underpass_arm_x1.stl`, `r3_10_worm_takeup_bracket_x1.stl`, copies of `r3_08d_upper_arm_x1.stl` and `r3_08c_upper_nozzle_holder_x1.stl`, `xgantry_page_rev36c_pre_rev36d.tsx`, `master_page_rev36c_pre_rev36d.tsx`.

- **r3_10 worm take-up bracket** stays a separate printed part from r3_08d. The old top-rear mounting flange (Y 284..292, Z 173.8..182.2, 2 x M3x16 at X 146 / 154.5, Z 178) is removed; it blocked straight +X access to the top-rear M4 gearbox bolt. New rear mounting flange on the right side: X 162..172, Y 287..292 (5.0 thick), Z 138..183.5, joined to the motor plate by a rear web X 134..162, Y 287..292, Z 158..183.5, notched around the two cradle tie bolt heads. Motor plate outline unchanged (X 134.0..139.6, Y 246..292, Z 131.5..186.5).
- **Mount bolts:** 2 x M3x12 at X 167.0, Z 144.0 and Z 182.0 (38.0 mm vertical spread). Heads sit on the flange front face Y 287. Stack: flange 5.0 + r3_08 front wall 2.6 + captive-nut slot 2.8 = 10.4 mm; bolt tip at Y 299.0, inside the rear wall (ends Y 300).
- **r3_08:** old r3_10 holes and hex pockets at X 146 / 154.5, Z 178 removed. Two new side-entry 5.80 mm captive-nut slots at X 167, Z 144 and 182: slot Y 294.6..297.4 (2.8 thick), open on the +X edge (X 174), 2.6 mm front wall and 2.6 mm rear wall, dia 3.3 through-bores.
- **r3_09:** added a dia 9.0 clearance scallop along X through the flange at the bottom-rear M4 axis (Y 281.2, Z 139), which previously blocked that bolt's +X access. Scallop reaches Y 285.7, 0.5 mm before the captive-nut slot at Y 286.2.
- **M4 gearbox access from +X** (printed parts): top-front clear through dia 11; top-rear clear through dia 11 (old r3_10 blocked it at dia 8.4); bottom-rear clear of printed parts through dia 9.0 (p09 scallop), but the return wire crosses this axis and is fitted after the bolts; bottom-front clear through dia 7.6, the take-up spool grazes at dia 8.4 (pre-existing, spool fitted after the bolts). M4 button head dia about 7.6 passes all four.
- **r3_07 U-table:** narrow hex-nut slots replaced by slide-in 2020 M3 T-nut slots. Mouth 6.3, bottom channel 11.2, closed floor 1.8 (Z 33.0..34.8), channel 4.2 high (Z 34.8..39.0), lips 2.0 (Z 39.0..41.0). Every slot has an 11.2 x 11.2 top drop-in pocket at one end, because the T-nuts slide in and do not twist in. Side slots load at their front (-Y) ends. Front slots: the end slot nearest each r3_07b clamp loads at its inner end, the others at their low-X ends (in the build frame).
- **r3_07 bar widths:** side bars thickened inward to 20.1 (left X 56.2..76.3, right X 223.7..243.8); walls beside the channel 5.9 outer, 3.0 inner. Front bar thickened inward to 17.2 (inner edge Y 115.95), front slot centre moved to yt + 8.6; walls 3.0 outer, 3.0 inner. r3_lib BAR_W unchanged.
- **r3_07b edge clamp:** M3 slot extended from local y 10.0 to 11.4 so the clamp screw can sit on the new front slot centre. Scene clamp screws moved to yt + 8.6 and the clamp nuts remodelled as 2020 slide-in T-nuts (10 x 10 base on the channel floor Z 34.9..37.4, 6 x 6 neck).
- r3_07c small-part crossbar is dropped from the build list and was not updated.
- Checks: r3_07, r3_07b, r3_08, r3_09, r3_10 all PASS (watertight, consistent winding, 1 body, overhang flags []). Print sizes: r3_07 187.6 x 120.0 x 8.0 (41.89 cm3, flat); r3_07b 9.0 x 24.0 x 6.0 (1.12 cm3); r3_08 57.0 x 124.0 x 48.0 (66.99 cm3, xface); r3_09 121.0 x 154.5 x 20.0 (36.29 cm3, xface); r3_10 46.0 x 55.0 x 38.0 (16.38 cm3, xface). Full scene collision comparison against the Rev 3.6c baseline (plate and small variants): no new overlaps; the only removed overlaps are the old hex nuts sitting in the new closed slot floor. New M3x12 mount bolts and captive nuts: no overlaps except the bolt thread inside its own nut.
- r3_08d and r3_08c unchanged (md5 `cdc9fb32fb6c3c2438af60862f51aad5` and `2e59d49eedd9100b989b33cb318e5580`).
- Viewers: X-Gantry page, offline HTML and master assembly page updated (master META.wires = []). The Rev 3.6c X-Gantry page and offline HTML had mismatched index buffers; both were rebuilt with consistent local indices. r3_08d stays at its 0.5 mm display simplification.
- Previews: `_rev36d/rev36d_r3_10_mount.png`, `_rev36d/rev36d_r3_07_tslots.png`.
- Changed STLs: r3_07, r3_07b, r3_08, r3_09, r3_10.

## Rev 3.6e (Dec 24 2026): nose ellipse profile carried back along the r3_08d upper arm
Archived before this change (suffix `_rev36d_pre_rev36e`) in `_archive/`: `build_rev3.py`, `scene_rev3.py`, `MANIFEST.md`, `wire_edm_rev35_x_gantry_viewer.html`, `r3_08d_upper_arm_x1.stl`, `xgantry_page_rev36d_pre_rev36e.tsx`, `master_page_rev36d_pre_rev36e.tsx`.

- **r3_08d only.** All other STLs are md5-identical to Rev 3.6d, including r3_08c (`2e59d49eedd9100b989b33cb318e5580`).
- Behind the Rev 3.6b ellipsoidal nose (Y >= 189.0), the cross-section is an elliptical arch of the nose aspect ratio 17.15/12, scaled with the plan half-width (12 mm at the nose, 20 mm along the arm, 24 mm at the rear flange). Material removed only, by intersection with that profile; added volume 0 relative to Rev 3.6c and to the pre-rounding Rev 3.6b arm.
- The nose crown arrives at Y 189.0 at Z 205.15 with zero slope. The crown stays at Z 205.15 through the nose captive-nut slots, so the nose flows into the spine without a step in the centre profile. In that slot zone the arch starts on vertical side walls at Z 197.4, because continuing the full ellipse down to the bottom would cut the side-entry slots and the front wall ahead of them.
- From Y 206.5 to 216 the sides drop to the full nose ellipse. Along the arm (about Y 216 to 262) the section is the nose ellipse scaled to the 20 mm half-width: crown Z 216.58, sides curving down to the bottom.
- From Y 262 to 285.5 the arch rises to the rear flange, which keeps vertical sides up to Z 223.0 and a crown of Z 224.8, so the rear captive-nut slots keep their wall. The rear mating face stays flat at Y 292.0, X 126..174.
- Volume 121463.3 to 79400.2 mm3 (-42063.1 mm3, -34.6 % vs Rev 3.6c). Engineering bounds X 126..174, Y 179.5..292.0, Z 188.0..224.8. Print size 48.0 x 36.8 x 112.5, yrear.
- Walls: nose slot front wall unchanged at 1.98 mm by the same march used on Rev 3.6c (manifest Rev 3.6c value 2.02 mm); wall above the nose slot roofs 4.33 mm; wall above the nose bore tops 3.87 mm; wall above the rear top captive-nut slot roofs 2.17 mm, unchanged from Rev 3.6c; rear mid and low slot roofs 6.21 mm. The lower rear bolt bores are 1.85 mm from the outer side face, the same as Rev 3.6c (side-entry mouth side).
- Checks: watertight, consistent winding, single body. Overhang flags []. Steep downward face area above the bed 390.4 mm2 (Rev 3.6c 391.7 mm2). r3_08c seating contact unchanged at 520.11 mm2. p08d has 0 overlaps in the plate and small scenes.
- Viewers: X-Gantry page, master assembly page (META.wires = []), and offline HTML updated. Only the p08d display mesh changed, simplified to 0.5 mm; index buffers checked consistent. STL is the full mesh.
- Preview: `_rev36e/rev36e_r3_08d_profile.png`.
- Changed STL: r3_08d only.

## Rev 3.6f (Dec 25 2026): Y leadscrew nut bracket hole check, r3_08e check, M3 captive-nut slot coupon
Archived before this check (suffix `_rev36e_pre_rev36f`) in `_archive/`: `build_rev3.py`, `scene_rev3.py`, `MANIFEST.md`, `r3_05_y_left_riser_bridge_x1.stl`, `r3_05b_y_nut_tower_x1.stl`, `r3_08e_x_nut_tower_x1.stl`, `r3_08c_upper_nozzle_holder_x1.stl`.

### r3_08c lower nozzle boss (not modified)
- Lower MK8 nozzle boss: Z 95.9 to 101.5, vertical height **5.6 mm**.
- Round bore dia **6.8 mm** from Z 95.9 to 98.9 (3.0 mm), centred at X 150, Y 170.
- Hex pocket AF **7.3 mm** (across corners 8.43 mm) from Z 98.9 to 101.5 (2.6 mm deep).

### r3_05b vs printed Y carriage r3_05
- Printed Y drive carriage is `r3_05` (Rev 3.6, mirrored left-right in Rev 3.4 when the Y rail/motor moved from bar_L to bar_R). Plate `rev3_queue/edm_plate1a_4part` used this same STL. `r3_06` is the idler roller yoke and has no MGN12H bolt holes.
- In the assembled right-side position, r3_05 saddle holes are dia 3.4 at (X 280, Y 148.75), (X 300, Y 148.75), (X 280, Y 168.75), (X 300, Y 168.75). Front pair Y 148.75 is the pair used by the bracket. Pattern is symmetric about the rail/leadscrew centre X 290 and about carriage centre Y 158.75.
- Current r3_05b foot pilots (dia 2.6, drill to 3.2) are at (X 280, Y 148.75) and (X 300, Y 148.75). Centre offset to the carriage holes: **0.00 mm**. Dia 9.0 bore centre is X 290, Z 45, on the Tr8x2 axis. Wall is flush with the carriage front face Y 136.75.
- Both exported STLs are the Rev 3.4 left-right mirrors of their build functions, and the scene applies the same mirror, so the printed carriage and the bracket stay in the same handedness. A left-right mirror also cannot shift this hole pattern, because the foot holes and the carriage holes are symmetric about X 290.
- **No geometry change to r3_05b.** Reprinting the carriage is not required. `build_rev3.py` unchanged.
- r3_08e foot pilots at (X 160, Y 320) and (X 160, Y 340) coincide with the r3_08 right-side MGN12H holes, offset **0.00 mm**. Bore on the X screw axis Y 330, Z 173.
- Both brackets: watertight, consistent winding, 1 body, overhang flags none, bed contact 150.2 mm2. r3_05b print 18.0 x 19.0 x 25.8 mm, 3.28 cm3, xface upright. r3_08e print 19.0 x 18.0 x 28.0 mm, 3.61 cm3, yfront upright. Rev 3.5f features retained (round dia 9 bore, 2.6 pilots, R1.0 inside fillet, proud flange heads for M3x10).
- Scene check, 195 items: the only overlaps on either bracket are the three modelled dia 3.0 flange-bolt shanks inside the dia 2.6 pilots (5.27 mm3 each), which clear once the pilots are drilled to 3.2. No printed-part collisions.

### New coupon
- `r3_m3_nut_slot_coupon_x1.stl`: 76.0 x 22.0 x 8.0 mm, 12.12 cm3, flat, support-free.
- 5 side-entry slots opening on Y 0, depth 11.0 mm, slot height 3.0 mm (Z 2.5 to 5.5), across-flats widths **5.90, 6.00, 6.10, 6.20, 6.30 mm**.
- Dia 3.3 mm vertical clearance bore through the centre of each slot (Y 5.5).
- Top-face engraved labels `5.9`, `6.0`, `6.1`, `6.2`, `6.3`, 0.6 mm deep.
- Watertight, consistent winding, 1 body, overhang flags none.
- Preview: `_rev36f/rev36f_brackets_and_coupon.png`.

## Rev 3.8a (Dec 27 2026):  glued ceramic retainer rings + adjustable inner-race spacers

Archived before this change (suffix `_rev38a_pre_retainers`) in `_archive/`: `build_rev3.py`, `scene_rev3.py`, `MANIFEST.md`, `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, `r3_09d_ceramic_retainer_flange_x2_rev38a_pre_retainers.stl`, the lower-arm drawings PDF, and the X-Gantry and master assembly page sources. The superseded flange STL was then moved to `_archive/r3_09d_ceramic_retainer_flange_x2_superseded_rev38a.stl`. Nothing deleted.

Why: the old r3_09d flanges had an integral inner-race spacer boss and a cheek over the outer race with clearance, so they were clamped and did not stay on the bearing. the designer wants retainers that glue to the ceramic bearing outer race and spin with it, separate inner-race spacers, and lateral adjustment by changing spacer size so the wire stays vertical under the upper nozzle. Both M8x25 and M8x35 bolts must work with a full nut. No tapped holes in plastic.

Bearing assumption: ceramic 608-2RS taken as 8 x 22 x 7 (r3_lib `BRG_D` 22.0, `BRG_W` 7.0). Inner race OD approx 12.0 (from `spacers_06.py`, marked approx). Race diameters were not measured.

- `r3_09` lower arm unchanged (md5 40a2fa300dc1b700cfaca1afbe59b6a0). `r3_09b` unchanged.
- New `r3_09d_ceramic_retainer_ring_x2.stl` (qty 2, identical): OD 26.0, axial length 2.70. Outboard face sits 0.30 inboard of the bearing side face. Bore: 45 deg lead-in dia 23.10 at the outboard face, glue land dia 22.30 (0.15 radial glue gap) from z 0.40 to 1.80, opening to dia 22.50 at the lip (0.25 radial clearance). Lips leave the 1.00 wire channel at the bearing mid-plane. 45 deg V funnel to OD 26.0. Prints flat, outboard face down.
- New `r3_09e_inner_race_spacer_<t>_x2.stl`, t = 1.0, 1.4, 1.8, 2.2, 2.6, 3.0, 3.4, 3.8, 4.2, 4.6, 5.0, 5.4. ID 8.40, OD 11.50, 0.25 edge breaks. They carry the M8 clamp between the arm plate / nut and the stationary inner race. Prints flat.
- Nominal stack (M8x25): arm plate X 140.0..144.7, left spacer 1.8, bearing 7.0 (X 146.5..153.5), right spacer 1.8, nut X 155.3..161.8, bolt tip X 165.0, 3.2 mm of thread past the nut. Grip 15.3, so 9.7 mm remains for the 6.5 mm nut.
- Adjustment: wire shift = left spacer - 1.8. Range -0.8 (left spacer 1.0) to +3.6 (left spacer 5.4). With M8x25 and at least 1.25 mm of thread past the nut: -0.8 to +2.4. M8x35 reaches +3.6 with 10.4 mm past the nut. +3.6 is the rail limit: retainer +X edge X 156.8, bottom rail chamfer starts X 157, 0.5 mm gap under the retainer OD.
- Clearance checks: all spacer combinations from the set with M8x35 protrusion >= 1.25 had zero solid overlap between retainers, spacers, bearing, nut and r3_09. Retainer-to-plate and retainer-to-nut axial gap = spacer thickness + 0.30 (minimum 1.30). Retainer to spacer radial gap about 5.5 mm.
- Fore/aft (Y): fixed by the round M8 bore in r3_09. Not adjustable without changing the arm; not changed.
- Scene: `p09d_A`, `p09d_B` now the rings; new `sp09e_L`, `sp09e_R`; front bolt shank drawn to the M8x25 tip X 165.0 (rear bolt shank also drawn to X 165.0, visual only).
- Checks: all new STLs watertight, 1 body, overhang flags none, flat print.
- Drawings: `project files close-up, ring/spacer sheet, spacer options sheet, combined PDF.

## Rev 3.8b (Dec 27 2026):  continuous V between the ceramic retainer rings

the designer: "we don't want to get between the retainers because the taper should be enough to center it in the retainers." Earlier (Dec 24): retainer flanges should taper for precise wire positioning.

Archived before this change (suffix `_rev38b_pre_vgroove`) in `_archive/`: `build_rev3.py`, `scene_rev3.py`, `MANIFEST.md`, `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, `r3_09d_ceramic_retainer_ring_x2_rev38b_pre_vgroove.stl`, the Rev 3.8a drawings PDF, and the X-Gantry and master page sources. Nothing deleted.

- Rev 3.8a rings had a straight lip bore and left a 1.00 mm straight-sided channel between the lips (X 149.5..150.5), and the lip bore was dia 22.50 (0.25 radial gap, equal to the wire diameter).
- Rev 3.8b `r3_09d_ceramic_retainer_ring_x2.stl`: OD 26.0, axial length 3.15 (was 2.70). The 45 deg taper runs straight from the outer rim (z 1.25) to the lip at z 3.15. Each lip is 0.05 mm from the bearing mid-plane, so the lips are at X 149.95 and 150.05 and the root gap is 0.10 mm. The two tapers form one continuous V that centers the wire on the outer race. No straight-sided slot.
- Lip bore dia 22.20, radial gap 0.10 to the 22.0 outer race, smaller than the 0.25 mm wire, so the wire cannot wedge under a lip. Root gap 0.10 is also smaller than the wire.
- Bore: lead-in dia 23.10 at the outboard face, glue land dia 22.30 (0.15 radial glue gap) from z 0.40 to 1.60 (X 147.2..148.4 and X 151.6..152.8 at nominal), then dia 22.20 from z 1.60 to the lip. Glue stays on the outboard land, away from the V and the wire.
- Outboard faces unchanged (0.30 inboard of the bearing side faces), so spacer stacks, bolt stacks and adjustment range are unchanged from Rev 3.8a. Spacers r3_09e unchanged. r3_09 unchanged.
- Checks: watertight, 1 body, no overhang flags, print 26.0 x 26.0 x 3.15 flat. Lip gap measured 0.10. No solid overlaps across the spacer combinations the M8x35 can clamp.
- Viewers: viewer_scene.json, offline X-Gantry HTML, X-Gantry page source and master assembly page source updated with the new ring mesh. Compiled page bundles not rebuilt.

## Rev 3.8c (Dec 27 2026):  one glued ceramic guide sleeve replaces the two retainer rings

the designer: "Or why not just make it a sleeve that we can adhere to?" One printed sleeve slides onto and is glued to the outer race of the ceramic 608 bearing, with a continuous V-groove centered on the bearing.

Archived before this change (suffix `_rev38c_pre_sleeve`) in `_archive/`: `build_rev3.py`, `scene_rev3.py`, `MANIFEST.md`, `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, `r3_09d_ceramic_retainer_ring_x2_rev38c_pre_sleeve.stl`, and the X-Gantry and master assembly page sources. The superseded Rev 3.8b ring STL was then moved to `_archive/r3_09d_ceramic_retainer_ring_x2_superseded_rev38c.stl`. Rev 3.8a/3.8b drawings moved to `_archive/ld127_drawings_rev38b/`. Nothing deleted.

- `r3_09` lower arm unchanged (md5 40a2fa300dc1b700cfaca1afbe59b6a0). `r3_09b` rear pulley unchanged. `r3_09e` spacers unchanged.
- New `r3_09d_ceramic_guide_sleeve_x1.stl` (qty 1): OD 26.0, length 6.40 (ends 0.30 inboard of the bearing side faces, X 146.8..153.2 at nominal). Bore dia 22.30 (0.15 radial glue gap on the 22.0 outer race). 45 deg lead-in chamfers to dia 23.10 at both ends, 0.40 long. Continuous 90 deg V-groove (45 deg flanks) centered on the bearing mid-plane, root dia 24.30, groove width 1.70 at the OD, 1.00 radial wall at the root. No slot between parts, no lips. Glue stays in the bore, away from the outside V. Prints flat, one end on the bed, support-free. Watertight, 1 body, no overhang flags, 26.0 x 26.0 x 6.4.
- Wire path (0.25 mm wire assumed): wire centre radius grows from 11.125 (wire on the ceramic OD) to 12.327 (V root R 12.15 + 0.125 / sin 45 deg). Cutting wire leans 0.98 deg from vertical toward -Y (front): wire centre Y 168.67 at Z 17.5 and Y 169.07 at the table ledge Z 41, versus 169.88 and 169.91 on the bare ceramic. About 1.2 mm forward at the bearing. Spacers adjust X only; correcting Y would need a change to the arm bore or nozzle position. Bottom return run rises 0.76 deg from the sleeve bottom to the rear pulley bottom; wire bottom surface Z 5.05, 1.05 clearance to the bottom rib top Z 4.0.
- Lateral adjustment unchanged: shift = left spacer - 1.8. M8x25: -0.8 to +2.4 with at least 1.6 mm thread past the nut. M8x35: up to +3.6. Both bolts use a full M8 nut; no tapped holes.
- Clearance checks: 144 spacer combinations reachable with the M8x35, zero solid overlaps between sleeve, spacers, bearing, nut and r3_09. Minimum sleeve-to-arm distance 0.49 mm (at +3.6, bottom rail chamfer). Sleeve-to-plate and sleeve-to-nut axial gap = spacer + 0.30 (minimum 1.30).
- Scene: `p09d_A`/`p09d_B` replaced by one `p09d` sleeve; `wire_cut` and `wire_return` redrawn on the sleeve path.
- Viewers: viewer_scene.json, offline X-Gantry HTML, and both Pages (master page, X-Gantry page) republished with the sleeve and redrawn wire. Compiled bundles contain `p09d` and no `p09d_A`/`p09d_B`.
- Drawings: `project files close-up `ceramic_bearing_closeup_assembled.png/.pdf`, `sheet_r3_09d_sleeve_r3_09e_spacers.png/.pdf`, `sheet_spacer_options_bolt_stacks.png/.pdf`, combined `wire_edm_lower_arm_r3_09_drawings_rev38c.pdf` (6 pages).

## Rev 3.8d (Dec 27 2026):  lower arm bearing bore moved rearward for a vertical cutting wire, captive-nut slots moved rearward

Archived before this change (suffix `_rev38d_pre_align`) in `_archive/`: `build_rev3.py`, `scene_rev3.py`, `MANIFEST.md`, `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, `r3_09_lower_underpass_arm_x1.stl`, and the X-Gantry and master assembly page sources. Rev 3.8c drawings archived in `_archive/ld127_drawings_rev38c/`. Nothing deleted.

- `r3_09_lower_underpass_arm_x1.stl` (md5 b9bf01ba3f9d811288c3e7df583e4829): front M8 bearing bore (dia 8.2) moved rearward 1.327 mm, from Y 181.000 to Y 182.327 (= YW 170.0 + sleeve wire-centre radius 12.327). Only the bore moved; the dia 20 boss and plate outline are unchanged (boss stays centred at Y 181.0). Bearing, sleeve, spacers, M8 bolt and nut move with the bore.
- Wire: 0.25 mm wire centre in the sleeve V is at R 12.15 + 0.125*sqrt(2) = 12.327. Front tangent is now at 180 deg, wire centre Y 170.000. Measured on the scene mesh: cutting wire centre X 150.000, Y 170.000 from Z 18 to Z 153, so 0.00 deg from vertical in both Y and X (was 0.98 deg, about 1.2 mm forward at the bearing). The upper guide is the F3 pulley drop at Y 170 (the upper nozzle holder r3_08c is unchanged).
- Return wire: bottom run from the sleeve bottom to the rear pulley bottom rises about 0.77 deg. Return wire bottom surface about Z 5.06, about 1.07 above the bottom rib top Z 4.0. Nearest return-wire to r3_09 distance 0.87 mm.
- Thin wall fix: both captive-nut slots moved 1.0 mm rearward, from Y 286.2..289.0 to Y 287.2..290.0. Rear wall 3.0 -> 2.0, front wall 2.2 -> 3.2. The dia 9.0 M4 gearbox bolt access scallop (axis Y 281.2, Z 125.0) is unchanged and reaches Y 285.7, so the wall to the lower slot (Z 115) is now 1.5 mm in Y (was 0.5). Nearest 3D distance from the scallop to the lower slot is about 4.8 mm. M4 access corridor along X unchanged; r3_09 does not intrude. M3 bolt axes unchanged at X 150, Z 115.0 and Z 146.0, aligned with the printed r3_08 hanger bores. M3x16 tip still ends at Y 284.0 and passes through the nut.
- Captive-nut slot width: the designer decided (Dec 27 2026) to keep 5.80 mm across flats on the lower arm. Final, no longer pending the Plate 1b coupon test. Slot depth 2.80.
- Sleeve `r3_09d_ceramic_guide_sleeve_x1.stl`, spacers `r3_09e_*`, rear pulley `r3_09b_rear_abs_pulley_x2.stl` unchanged.
- Bolt stacks unchanged (moved in Y only): nominal grip 15.3; M8x25 has 3.2 mm past the nut, M8x35 has 13.2 mm. M8x25 shift -0.8 to +2.4, M8x35 up to +3.6, full M8 nut, no tapped holes.
- Checks: r3_09 watertight, winding consistent, 1 body, no overhang flags, print xface 121.0 x 154.5 x 20.0. 144 spacer combinations reachable with M8x35: zero overlaps, minimum sleeve-to-arm distance 0.50 mm. No new overlaps of the moved bearing stack with neighbouring parts.
- Scene: front bearing stack placed at Y_BRG_SLV; `wire_cut` vertical; return wrap updated.
- Viewers: viewer_scene.json, offline X-Gantry HTML, and both Pages updated with the new r3_09, moved bearing stack and vertical cutting wire.
- Drawings: `project files and `project files close-up `ceramic_bearing_closeup_assembled.png/.pdf` (numbered balloons with a key), updated sheets 1 and 2, combined `wire_edm_lower_arm_r3_09_drawings_rev38d.pdf` (6 pages).
- Print set, lower arm sub-assembly, Hyper PLA: r3_09 x1 (xface), r3_09d sleeve x1 (flat, one end down), r3_09e 1.8 spacers x2 nominal plus the other spacer sizes as needed (flat), r3_09b rear pulley x2 (flat).

## Rev 3.8e (Dec 27 2026): Upper arm r3_08d support-free captive-nut slots
- Problem: in the yrear print orientation (rear flange Y 292 flat on bed, -Y print-up), all 4 rear side-entry nut slots had flat 11.2 x 5.8 mm horizontal ceilings at z_p 5.2 mm, the 4 rear blind bolt bores had flat ceilings at z_p 6.5 mm, and the 4 nose nut slots had flat 2.8 mm ceilings at z_p 91.9 / 100.9 mm. Slicing with supports packed the rear nut slots and bolt bores with support columns and interface layers.
- Geometry changes in `build_08d()`:
  - Local M3 captive-nut sizing for FT-5 Hyper PLA (5.43 mm AF / 6.27 mm AC / 2.40 mm thick nuts): `ARM_CN_AF = 6.10 mm` (was 5.80; slip fit while 0.17 mm below 6.27 AC so nut cannot spin), `ARM_CN_H = 3.00 mm` (was 2.80), `ARM_CN_BORE = 3.50 mm` (was 3.30), `ARM_CN_DEPTH = 3.40 mm` past bolt center (was 3.20).
  - Rear flange thickened 1.0 mm forward (Y 283.5 -> 282.5; 9.5 mm total, 1.40 mm clear of take-up motor). All 4 rear slots keep the 2.40 mm rear bearing wall (Y 289.6..292.0) and add a 45-degree self-supporting gable roof (Y 286.6 -> apex Y 283.55, leaving 1.05 mm solid front wall). Rear bolt bores (dia 3.50) terminate into the nut slot (Y 286.5..292.5) with zero blind-bore ceiling; M3x14 tip (Y 286.0) sits inside the 4.90 mm wide gable.
  - All 4 nose slots keep the 2.40 mm floor (Z 188.0..190.4) and add a 45-degree self-supporting gable roof on the -Y (+z_p) side (+1.50 mm to y - 4.55, leaving 1.40 mm web between rear and front slots). Nose bores are dia 3.50 teardrops pointing -Y (+z_p) to blind top Z 195.0 (vertical wall in yrear).
- STL: `r3_08d_upper_arm_x1.stl` MD5 `68d93d15d142f3ee49c254588394e7ee` (archived pre-change snapshot: `_archive/pre_ld128_r3_08d_20261227.zip`).
- Checks: watertight, consistent winding, 1 body, 70.35 cm3, print yrear 48.0 x 40.0 x 111.5 mm, zero steep overhangs in yrear (supports OFF), 0.0000 mm3 overlap with r3_08, r3_08c, and take-up motor.
- Viewers updated: `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, Master Assembly Page (`internal page`), and X-Gantry Page (`internal page`).
- Section drawing: `project files

## Rev 3.8h (Dec 27 2026): Upper arm r3_08d nose nut slots back to flat rectangular roofs; X-Gantry views show current nozzle holder
Archived before this change (snapshot `_archive/pre_ld128_rev38h_r3_08d_08c_20261227.zip`): `build_rev3.py`, `r3_08d_upper_arm_x1.stl`, `r3_08c_upper_nozzle_holder_x1.stl`, `MANIFEST.md`, `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, `scene_rev3.py`, and the Rev 3.8g Master Assembly, X-Gantry and standalone nozzle holder page sources. Nothing deleted.

- the designer (Dec 27 2026): the nose bolts do not need the triangular slot roof; the earlier arm printed fine without it. Also the nozzle holder was not updated on the X-Gantry page.
- Change in `build_08d()`: the 45 deg gable roof is removed from the 4 nose captive-nut slots, restoring the original flat rectangular nose slot profile (slot Z 190.4..193.4, 3.00 mm thick). Nose teardrop bolt holes (dia 3.50, blind top Z 195.0) unchanged. The 4 rear slots keep their 45 deg gable roofs. Slot thickness 3.00, bore 3.50, depth 3.40, 9.5 mm rear flange and rear slot AF 5.90 unchanged.
- Nose slot width: with the flat roof, the Rev 3.8g nose slots (model AF 5.80, Y 191.10..196.90 and 200.10..205.90) sliced at 5.60 mm printed AF, because the bridge layer at the flat roof closed one layer early. The -Y (print-up) side of each nose slot was extended 0.10 mm, floor (+Y side) unchanged: model Y 191.00..196.90 and 200.00..205.90, model AF 5.90, slot centre 0.05 mm toward -Y from the bolt axes Y 194.0 / 203.0. `ARM_CN_AF_NOSE = 5.80` plus `ARM_CN_NOSE_ROOF_EXT = 0.10`.
- STL: `r3_08d_upper_arm_x1.stl` MD5 `897a60ca3170170e1120adf23447934b` (Rev 3.8g was `b5e71f470f91139d82c75b9f1a90b064`). The intermediate flat 5.80 model that printed 5.60 is kept at `project files
- Checks: watertight, consistent winding, 1 body, 70.50 cm3, print yrear 48.0 x 40.0 x 111.5 mm, zero steep overhangs (`check_overhangs == []`). Boolean diff vs Rev 3.8g: changes only in the 4 nose slots (gables filled, roof side extended 0.10 mm).
- Verification slice (PrusaSlicer, the print coordinator's Rev 3.8f profile, 0.20 mm layers, yrear, supports off): no support extrusions; nose slots printed floor 86.20 / 95.20, last full-width layer top 92.00 / 101.00, printed AF 5.80 mm on all 4; rear slots printed 5.90 mm on all 4; no slot wider than 5.90 mm. Cavity check over 159 layers with slots or holes: no extrusion inside any slot or bolt hole. Estimate 2 h 41 min, 60.23 g.
- Nozzle holder `r3_08c_upper_nozzle_holder_x1.stl` unchanged, MD5 `6781e4deb842769cdb4b77ef5716712f` (current, with the Dec 26 front bolt head relief). It was out of date on the X-Gantry page (`internal page`) and the offline `wire_edm_rev35_x_gantry_viewer.html`, which both still showed the pre-Dec 26 nozzle holder (volume 26.47 cm3, up to 2.10 mm off). Both now show the current nozzle holder in the same position (bounds X 138..162, Y 164..207.5, Z 98..188). `viewer_scene.json`, the Master Assembly page and the standalone nozzle holder page (`internal page`) already had the current nozzle holder.
- Viewers updated: `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, Master Assembly Page (`internal page`) and X-Gantry Page (`internal page`) now show the Rev 3.8h upper arm. Live pages read back and checked.
- Section drawing: `project files

## Rev 3.8g (Dec 27 2026): Upper arm r3_08d nose nut slots print at 5.80 mm AF (were 6.00 mm printed)
Archived before this change (snapshot `_archive/pre_ld128_rev38g_r3_08d_20261227.zip`): `build_rev3.py`, `r3_08d_upper_arm_x1.stl`, `MANIFEST.md`, `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, `scene_rev3.py`, and the Rev 3.8f Master Assembly and X-Gantry page sources. Nothing deleted.

- Finding (Rev 3.8f G-code, PrusaSlicer 2.8.1, 0.20 mm layers, yrear, supports off): the 4 nose nut slots have their across-flats direction vertical in print. Model floor print Z 86.05 / 95.05 and roof start 91.95 / 100.95 (5.90 mm). Printed floor 86.00 / 95.00 and last full-width layer top 92.00 / 101.00, so the printed full-width opening was 6.00 mm, over the designer's 5.90 mm maximum. The 4 rear slots printed 5.90 mm.
- Change: new `ARM_CN_AF_NOSE = 5.80` used only by the 4 nose slots in `build_08d()`. Nose slots stay centred on the bolt holes (Y 194.0 and 203.0): model floor/roof-start now Y 191.10/196.90 and 200.10/205.90. Nose gable apex moves to y - 4.40; 45 deg roof kept. Rear slots stay `ARM_CN_AF = 5.90`. Slot height 3.00, bore 3.50, depth 3.40 unchanged.
- Why 5.80: test slices of nose AF 5.82, 5.84, 5.86 and 5.90 all printed 6.00 mm; 5.80 printed 5.80 mm. With 0.20 mm layers a centred nose slot prints 6.00 or 5.80 mm, never 5.90 mm, so 5.80 is the closest printed width at or under 5.90 mm.
- STL: `r3_08d_upper_arm_x1.stl` MD5 `b5e71f470f91139d82c75b9f1a90b064` (Rev 3.8f was `5e8e4e29ec52e75bb9d02423a2d3fc3e`).
- Checks: watertight, consistent winding, 1 body, 70.43 cm3, print yrear 48.0 x 40.0 x 111.5 mm, zero steep overhangs (`check_overhangs == []`). Verification slice with the print coordinator's Rev 3.8f profile: no support extrusions; nose slots printed floor 86.20 / 95.20, last full-width layer top 92.00 / 101.00, printed AF 5.80 mm on all 4; rear slots printed 5.90 mm on all 4. Estimate 2 h 41 min, 60.20 g.
- Viewers updated: `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, Master Assembly Page (`internal page`), and X-Gantry Page (`internal page`). Only p08d changed in each.

## Rev 3.8f (Dec 27 2026): Upper arm r3_08d nut slots tightened 6.10 -> 5.90 mm AF
- Change: per the designer's coupon feedback ("5.9 at most"), tightened `ARM_CN_AF` in `build_08d()` from `6.10 mm` to `5.90 mm` across flats on all 8 captive-nut slots (4 rear flange, 4 nose).
- Preserved: 45-degree self-supporting gable roofs on all 8 slots, `ARM_CN_H = 3.00 mm`, `ARM_CN_BORE = 3.50 mm`, `ARM_CN_DEPTH = 3.40 mm`, and 9.5 mm rear flange (Y 282.5..292.0). Rear gable apex shifts to Y 283.65 (1.15 mm solid front wall; M3x14 tip at Y 286.0 sees 4.70 mm width); nose web between rear gable apex and front slot rises to 1.60 mm.
- STL: `r3_08d_upper_arm_x1.stl` MD5 `5e8e4e29ec52e75bb9d02423a2d3fc3e` (archived Rev 3.8e snapshot: `_archive/pre_ld128_rev38f_r3_08d_20261227.zip`).
- Checks: watertight, consistent winding, 1 body, zero steep overhangs in yrear (supports OFF), 0.0000 mm3 overlap with r3_08, r3_08c, and take-up motor.
- Viewers updated: `viewer_scene.json`, `wire_edm_rev35_x_gantry_viewer.html`, Master Assembly Page (`internal page`), and X-Gantry Page (`internal page`).
- Section drawing: `project files

## Rev 3.8i (Dec 27 2026): r3_08f spool holder dowel holes opened into slots ()
Snapshot before this change: `_archive/pre_ld130_spool_slots_20261227_1947.zip` (r3_08f STL, build_rev3.py, scene_rev3.py, r3_lib.py, MANIFEST.md, viewer_scene.json, offline X-Gantry HTML, master / X-Gantry / wire management page sources).
- the designer: the X carriage holds the dowels too close to the vertical riser (the r3_08 hanger plate, Y 292..300) to put geometry in between. The closed dia 5.30 dowel bores in r3_08f left only a 0.85 mm front wall (bore front Y 300.85, tab front face Y 300.0).
- Change: both dowel bores of `r3_08f` are opened into slots toward -Y (front, toward the hanger plate). Each slot is 5.30 mm wide (same as the bore, DOWEL_D_08F), runs from the bore centre Y 303.5 out through the front face Y 300.0, and is open through the full height Z 167.0..178.0 (tab plus dia 9.5 boss). Dowel positions unchanged at (X 137, Y 303.5) and (X 163, Y 303.5). r3_08 dowel bores unchanged.
- Installation: set the holder on the saddle shifted about 12 mm rearward (+Y), then slide it forward (-Y) so the dowels enter the open slot mouths; the closed rear of each slot seats the dowel. In use the holder is held by the existing rear-center vertical M3x12 at (X 150, Y 349).
- `r3_08f_spool_cradle_x1.stl`: volume 26.177 -> 26.012 cm3 (165.6 mm3 removed, nothing added). Engineering bounds unchanged X 126..174, Y 300..352, Z 167..231.5. Prints `flat`, watertight, single body, `check_overhangs == []`. MD5 `5a930e667342737f3ad687c06f89202d` (was `b3dd317311937f6b49693c717777944f`). Not sent to print.
- Viewers: `viewer_scene.json`, offline `wire_edm_rev35_x_gantry_viewer.html`, X-Gantry page page and master assembly page page updated with the new p08f mesh only (other items byte-identical). Wire management page page has no cradle mesh (text mention of the rear face only), unchanged.
- Drawing: `project files and `.pdf`.

## Rev 3.8j (Dec 27 2026): r3_08f spool holder dowel slots widened to 5.60 mm with lead-in chamfers ()
Snapshot before this change: `_archive/pre_ld130_slot560_20261227_1956.zip` (r3_08f STL, r3_08 STL, build_rev3.py, scene_rev3.py, r3_lib.py, MANIFEST.md, viewer_scene.json, offline X-Gantry HTML, master / X-Gantry / wire management page sources).
- the designer agreed to widen the open dowel slots to 5.60 mm and add a small chamfer at each opening, since the dowels only constrain the holder.
- Change in `build_08f()`: new `DOWEL_SLOT_W_08F = 5.60` sets both the round seat and the open channel of both slots (was 5.30). New `DOWEL_SLOT_CHAMFER_08F = 0.8`: a 45 deg lead-in on both sides of each front mouth, from 7.20 mm wide at the front face Y 300.0 to 5.60 mm at Y 300.8, through the full height Z 167.0..178.0. Slots still open toward -Y (front, toward the hanger plate).
- Unchanged: dowel positions (X 137 and X 163, Y 303.5), slot direction, rear-center M3x12 retention, and the X carriage `r3_08` (MD5 `d2d4883d1fcc78909575062933761f4a`).
- Clearance to the dia 4.99 mm dowel: 0.305 mm per side (was 0.155 mm). Seat back moves from Y 306.15 to Y 306.30.
- `r3_08f_spool_cradle_x1.stl`: volume 26.012 -> 25.947 cm3 (64.7 mm3 removed, nothing added; removed material lies only in the two slot regions, X 133.4..140.6 and X 159.4..166.6). Engineering bounds unchanged X 126..174, Y 300..352, Z 167..231.5. Prints `flat`, watertight, single body, `check_overhangs == []`. MD5 `96c6e33de7a03b34214679d71cd184ce` (was `5a930e667342737f3ad687c06f89202d`). Not sent to print.
- Viewers: `viewer_scene.json`, offline `wire_edm_rev35_x_gantry_viewer.html`, X-Gantry page page and master assembly page page updated with the new p08f mesh only. Wire management page page has no cradle mesh, unchanged.
- Drawing: `project files and `.pdf`.

## Rev 3.8k (Dec 27 2026): new r3_18 outside corner bracket, rear-left base corner ()
Snapshot before this change: `_archive/pre_ld129_corner_bracket_20261227_2006.zip` (MANIFEST.md, build_rev3.py, scene_rev3.py, r3_lib.py, viewer_scene.json, offline X-Gantry HTML, r3_08f / r3_08d / r3_16 STLs, master / X-Gantry / T-nut map / dashboard page sources).
- the designer asked for an outside corner bracket on the base corner where the X motor sits, for more vertical frame rigidity, not an inside corner bracket because the resistor sits on top. He approved the v3 plain full L by asking to print it with the r3_08f spool holder at 8:05 PM ET.
- New part `r3_18_outside_corner_bracket_x1.stl` (r3_18 was unused; r3_17 / r3_17a / r3_17b / r3_17c are the unified enclosure). Byte-identical copy of the approved print STL `project files MD5 `9430d091ab090c54d05c5c479ee29e0d`. Approved installed-position source `DRAFT_v3_full_L_outside_corner_bracket_rear_left_x1.stl` MD5 `398a0c5fa69470aa2683f8aa5aba26b7`.
- Geometry (installed, frame coords X right, Y rear, Z up): 6 mm thick plain L. Left leg on the bar_L outside face, X -6..0, Y 250..346. Rear leg straight uniform 6 mm wall on the bar_Rr rear face, Y 340..346, X 0..52. Height Z 0..19.5 (0.5 mm below the bar tops, so the resistor still sits on top). 1.5 mm corner relief notch at the inside corner so it seats flat on a slightly rounded or burred extrusion corner. 4 x dia 3.4 holes at Z 10: left Y 272, 302 and rear X 32, 48. Fasteners: 4 x M3x12 with sliding T-nuts. Volume 16.967 cm3. Print orientation flat, extents 58 x 96 x 19.5 mm, watertight, single body, `check_overhangs == []`.
- Builder: `build_18()` added to `build_rev3.py` (same construction as `project files hole cylinders at 64 segments) and listed in `PARTS` with orientation `flat`. Its output matches the approved installed STL vertex for vertex. Scene: `scene_rev3.py` adds `p18` (static, Frame group).
- Known overlap, accepted: the straight rear leg overlaps the modeled rear hook of the r3_16 resistor hold-down clip (286.65 mm3). the designer was told about this overlap and approved the plain bracket. Geometry not changed.
- Viewers: `viewer_scene.json` (local, simplified like the other printed parts) and the master assembly page page (full resolution) each gained the p18 mesh appended at the end; all 218 existing items unchanged. X-Gantry standalone page page and offline `wire_edm_rev35_x_gantry_viewer.html` show only the X carriage assembly (X 85.8..197, no base bars), so they do not show this corner and were left unchanged. T-nut map 37baf1ab is a Dec 24 fastener schedule without printed bracket geometry, left unchanged.
- Drawings: `project files

## Rev 3.8l (Dec 27 2026): r3_08f spool holder widened to a 51 mm inner gap for the designer's 45 mm spool ()
Snapshot before this change: `_archive/pre_ld130_spool51_20261227_2010.zip` (r3_08f STL, r3_08 STL, r3_18 STL, build_rev3.py, scene_rev3.py, r3_lib.py, MANIFEST.md, viewer_scene.json, offline X-Gantry HTML, master / X-Gantry / wire management page sources).
- the designer: his wire spool is 45 mm wide. The Rev 3.8j holder had only 36 mm between its 6 mm arms (inner faces X 132 and 168). the designer approved widening it ("ok update it").
- Change in `build_08f()`: new `CRADLE_HALF_W_130C = 31.5` replaces the half width 24, so the arms are centred on XC 150 with a 51 mm inner gap. Inner faces X 124.5 and 175.5, outer faces X 118.5 and 181.5, arms still 6.0 mm thick, overall width 63 mm (was 48).
- Stack across the 51 mm gap: 1.0 running clearance + 2.0 felt drag washer + 45.0 spool + 2.0 plain washer + 1.0 running clearance. Modeled: felt X 125.5..127.5, spool X 127.5..172.5, plain washer X 172.5..174.5.
- Unchanged: 5.60 mm open dowel slots with 0.8 mm 45 deg chamfers, dowel positions (X 137 and X 163, Y 303.5), rear-center M3x12 at (X 150, Y 349), and the printed X carriage `r3_08` (MD5 `d2d4883d1fcc78909575062933761f4a`). Boolean comparison of the dowel region against the Rev 3.8j STL: difference volume 0.
- Axle: M8x75 replaces M8x60. Grip through both arms 63 mm; with the modeled 6.5 mm nylon-lock nut about 5.5 mm of thread remains past the nut. M8x70 would leave only about 0.5 mm. Records show M8x25, M8x35 and the current M8x60; no M8x75 is recorded on hand.
- Clearances: holder to r3_08e X nut tower 2.0 mm; to the brass nut flange 4.013 mm; to the brass nut body 9.0 mm; lead screw about 3.0 mm through the tunnel. Zero solid overlap between holder, spool, washers, axle, nut and r3_08e. X travel checked at +/-60 and +/-70 mm: no stationary part closer than the lead screw.
- `r3_08f_spool_cradle_x1.stl`: volume 25.947 -> 27.657 cm3. Print extents 63.0 x 52.0 x 64.5 mm. Engineering bounds X 118.5..181.5, Y 300..352, Z 167..231.5. Prints `flat`, watertight, single body, overhang check PASS. MD5 `973766b87b4be9f02bbd711a3b7754a7` (was `96c6e33de7a03b34214679d71cd184ce`). Not sent to print; the combined print with r3_18 stays on hold with the print coordinator.
- Scene `scene_rev3.py`: spool modeled 45 mm wide, washers moved out to the new inner faces, axle drawn as M8x75 (shank X 113.2..193.5, hex head on the left), nut X 181.5..188.0.
- Viewers: `viewer_scene.json`, offline `wire_edm_rev35_x_gantry_viewer.html`, X-Gantry page page and master assembly page page updated for p08f, spool_supply, bolt_spool, nut_adjust, felt_spool and washer_spool only. The r3_18 corner bracket (p18) from Rev 3.8k is preserved. Wire management page page has no cradle mesh, unchanged.
- Drawing: `project files and `.pdf`.
