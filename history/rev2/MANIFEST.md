# Desktop Wire EDM ,  Rev 2 Printable ABS STL Manifest

Generated: 2026-12-22
Directory: `project files (Rev 1 files left untouched in `project files)
Printer target: the designer's FT-5 (300 × 300 mm bed, 0.6 mm nozzle, ABS, support-free)

## 3D Assembly Verification Summary
- **Solid-to-solid overlaps (nominal):** **0.000 mm³** (ZERO collisions across all 12 Rev 2 STLs, 6 unchanged `01` corner plates, 7 active uncut 300 mm `2020` bars, uncut 300 mm `MGN12H` rails, `Tr8x2` leadscrews, NEMA 17s, couplers, acrylic tank, the print coordinator's top rim & bottom cradle, cutting wire, return wire, and ceramic bearing)
- **(SUPERSEDED by the Wire-Feed Assembly Update below) Wire plumbness & 180° U-wrap:** **0.000 mm** lateral X offset (**0.000°** plumb) from `08` MK8 nozzle (`X=165.0, Y=195.0, Z=95.0`) straight down to the front tangent of the single `608-2RS` ceramic bearing (`Ø22 × 7 mm` at `X=165.0, Y=206.0, Z=28.0`), wrapping 180° around the bottom and exiting vertically up along the rear tangent (`X=165.0, Y=217.0`, `12.0 mm` clear of the `09` J-arm stem)
- **2020 extrusion budget:** **7 of 8** uncut `300 mm` bars used (4 base perimeter + 1 X-beam + 1 rear wire column + 1 upper wire arm; **1 spare bar**, zero cuts required)
- **Right-side `608-ZZ` roller leg (`06`):** Bottom tangent of `608-ZZ` bearing sits at `Z = 20.00 mm` on `bar_R`; vertical leg clears the print coordinator's tank rim by **26.9 mm** across full Y travel
- **(Throat figures SUPERSEDED, see update below) Usable machine travel:** **204 mm (X)** × **90 mm (Y)** (`c_x = 63..267 mm`, `c_y = 40..130 mm`); with a `Ø40 mm` test blank, **204 mm (X)** × **84 mm (Y)** collision-free against tank, J-arm stem, and vertical return wire leg (`22 mm` throat between cutting and return wire)
- **Key clearances:** `09` J-arm arch **+7.20 mm** above the print coordinator's tank rim (zero holes in acrylic tank); `09` stem **5.80 mm** inside tank rear wall; `07` dipper shelf **+17.00 mm** above ceramic bearing; `13` logic box exit comb **12.90 mm** below `11` power box lower tab

## Unchanged Already-Printed / Printing Parts (from Rev 1)
- `project files ,  **qty 6 total** (4 on bottom face `Z = -5..0` of base frame, 2 on upper wire C-arm joint `±X` faces). Note: rear `02` T-plate is replaced by `13_logic_board_tjoint_box_base_x1.stl`.

## Rev 2 STL Parts List (18 Files incl. centred-wire update, All Verified PASS)

| # | Filename | Qty | Print Orientation BBox (mm) | Vol (cm³) | Est. ABS (g) | Verification | Key Rev 2 Upgrade |
|---|---|---:|---|---:|---:|---|---|
| 03 | `03_nema17_end_mount_x2.stl` | 2 | 44.0 × 67.0 × 52.0 | 23.96 | 13.7 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Side-mounted on 2020 T-slot; leaves top face 100% clear for uncut 300 mm MGN12H rail |
| 04 | `04_608zz_end_block_x2.stl` | 2 | 34.0 × 62.0 × 53.0 | 17.30 | 9.9 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Side-mounted matching bearing block; leaves top face 100% clear for uncut 300 mm MGN12H rail |
| 05 | `05_y_riser_integrated_nut_x1.stl` | 1 | 72.0 × 95.0 × 34.0 | 72.94 | 41.7 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Replaces old 05+06; integrated Tr8x2 nut flange; riser column offset 10 mm clear of screwY |
| 06 | `06_x_beam_right_roller_leg_x1.stl` | 1 | 64.0 × 20.0 × 105.0 | 41.07 | 23.5 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | NEW passive right-side support leg with Ø8.2 mm M8 clevis for 608-ZZ rolling on bar_R |
| 07 | `07_x_workpiece_dipper_arm_x1.stl` | 1 | 94.0 × 119.5 × 24.0 | 27.67 | 15.8 | PASS (wt, wc, 1 body, 0 ovh) | REDESIGNED (3 parts 07/07b/07c): carriage bracket with Tr8x2 nut flange (same 4x M3 on carX) plus an L link to the -X side; M3 screws drop into 07b. Prints flat on Z=161 |
| 07b | `07b_dipper_stem_plate_x1.stl` | 1 | 81.5 × 128.5 × 12.0 | 125.67 | 71.9 | PASS (wt, wc, 1 body, 0 ovh) | NEW: stem plate hangs on the -X side of the blank (X -76..-64 from carX), 45 deg gusset, so the whole Y window belongs to the blank. Prints on its X face |
| 07c | `07c_blank_clamp_frame_x1.stl` | 1 | 112.5 × 89.0 × 14.5 | 36.00 | 20.6 | PASS (wt, wc, 1 body, 0 ovh) | NEW: blank clamp frame, 85 x 85 pocket, 2.0 mm rails, 4 corner pads (blank bottom Z 37.5), 2 M3 edge-clamp screws (no holes in blank). Frame bottom Z 32.5. Prints flat |
| 08 | `08_upper_mk8_nozzle_holder_x1.stl` | 1 | 46.6 × 204.1 × 20.0 | 36.92 | 21.1 | PASS (wt, wc, 1 body, 0 ovh) | REDESIGNED for wire at Y=149.35: stem BEHIND the wire (Y 159.35..169.35), boss reaches forward, guide MK8 raised to tip Z 195; M6 stack + ring terminal metal to metal |
| 08b | `08b_upper_supply_spool_holder_x1.stl` | 1 | 56.0 × 35.0 × 51.0 | 22.99 | 13.1 | PASS (wt, wc, 1 body, 0 ovh) | REDESIGNED: spool yoke now in FRONT of the wire (spool centre Y 131.35) so the supply wire still drops plumb; M8x65 axle, felt + adjuster nut drag |
| 09 | `09_lower_j_arm_ceramic_guide_x1.stl` | 1 | 129.7 × 118.5 × 20.0 | 40.75 | 23.3 | PASS (wt, wc, 1 body, 0 ovh) | REDESIGNED: 90-degree under-pass J-arm, bearing at Y 160.35, 82 mm bottom leg with low web (X +-10, Z 1.5..4.0), hooks over rear rim, 0 tank holes |
| 09b | `09b_rear_abs_return_pulley_x1.stl` | 2 | 22.0 × 22.0 × 7.0 | 2.20 | 1.3 | PASS (wt, wc, 1 body, 0 ovh) | Unchanged: 22 OD x 7 grooved ABS pulley, 608-ZZ drop-in (print qty 2 incl. spare) |
| 09d | `09d_front_bearing_retainer_flange_x2.stl` | 2 | 26.0 × 26.0 × 1.8 | 0.72 | 0.4 | PASS (wt, wc, 1 body, 0 ovh) | Unchanged: D26 x 1.8 flange keeps wire on the front 608-2RS (print 2) |
| 10 | `10_worm_motor_2020_mount_x1.stl` | 1 | 55.0 × 45.0 × 5.0 | 11.47 | 6.6 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | ON HOLD until the worm motor arrives. STL unchanged; mounted mirrored so it extends forward (origin X=155, Y=296.5, Z=205) on the rear column |
| 11 | `11_power_board_vertical_box_base_x1.stl` | 1 | 100.1 × 83.6 × 47.0 | 78.46 | 44.9 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Zero-cantilever flat rear-column mount, 42 mm interior (caps + MOSFET heatsink), 3 vents, 4-wire zip-tie comb |
| 12 | `12_power_board_vertical_box_lid_x1.stl` | 1 | 89.6 × 69.6 × 9.0 | 18.75 | 10.7 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Splash-resistant drip-skirt lid for 11 with exit-comb relief |
| 13 | `13_logic_board_tjoint_box_base_x1.stl` | 1 | 89.6 × 94.1 × 33.0 | 72.17 | 41.3 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Zero-cantilever structural 5 mm T-plate back wall (3×M3 bar_Rr + 2×M3 col, 20 mm pitch), Pico USB, 5-wire comb |
| 14 | `14_logic_board_tjoint_box_lid_x1.stl` | 1 | 89.6 × 69.6 × 9.0 | 18.42 | 10.5 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Splash-resistant drip-skirt lid for 13 with USB & exit-comb reliefs |


## Wire-Feed Assembly Update B (2026-12-22, CENTRED WIRE, supersedes Update A and the Y=195 numbers)
Y=195 versions are kept in `_prev_y195`; the 180-deg wrap versions in `_prev_180wrap`. Scripts: `build_wirefeed.py`, `scene_wirefeed.py`, `audit_wirefeed.py` (results `audit_wirefeed.json`), `render_wirefeed.py`. Print estimates and queue: the print coordinator.
- **Wire position:** exact Y midpoint between the print coordinator's front rim lip (Y=57.5, read from the rim STL section) and the vertical spent wire (Y=241.2): **Y_wire = 149.35** (acrylic inner faces are 54.4 front / 249.6 rear at the floor). Clear in FRONT of the wire = **91.85 mm**, BEHIND the wire = **91.85 mm** (was 46.2 behind and about 141 in front).
- **Plumb:** 0.0000 mm lateral offset over 190.4 mm = **0.000 deg** (guide MK8, power MK8, wire, front 608-2RS tangent, all X=165.0, Y=149.35).
- **Overlaps:** **0.000 mm³** between all solids at nominal c=(165, 86.35), at both Y limits (c_y 44.35 and 128.35), both X limits (c_x 123 and 207) and at the mechanical Y extremes c_y=40 and 130, with an 80 x 80 x 50 and an 84 x 84 x 50 blank. The only intersection is the intended wire kerf through the blank. At c_y=130 the wire reaches the front rail of 07c (that is why the cut window ends at 128.35).
- **Collision-free carriage window (1 mm / 2 mm sweeps, solids only):** c_y 40..130 (full 90 mm), c_x 122..212 (stem plate vs the print coordinator's rim lip below, 08 holder above). Cutting window with the wire inside the pocket: **c_y 44.35..128.35 (84 mm) and c_x 123..207 (84 mm)**. Set X soft limits to about 122..212 so the stem plate never reaches the rim lip.
- **Usable workpiece envelope:** pocket **85 (X) x 85 (Y) x 52.5 (Z)** mm: blank up to 84 x 84, Z from 37.5 (pad tops) to 90 (waterline; nozzle tip is at 95.0). A full 80 x 80 x 50 blank is the audited case. Round contours up to about 82 to 84 mm diameter (corner pads stay 8 mm outside an 84 mm circle).
- **Z:** return wire Z=6.5; J-arm top Z=27.5; 09d flange tops Z=30.5; carrier frame bottom Z=32.5 (2.0 clear); blank bottom Z=37.5 (31.0 above the return wire). The flange tops, not the return wire, limit how low the shelf can go.
- **Edge clamping:** 2 M3 screws through 07c ears push the blank to the -X fence, 4 corner pads support it, nothing is drilled in the blank. 07c rails and pads are in the wire plane only outside the pocket edge.
- **Min gaps (mm, over all audited poses):** 07c to 09d flanges 2.0; stem plate to rim lip 2.7; 07c to 09 stem ribs 3.15; 07c to front bearing 4.0; stem plate to acrylic 4.48; 07c to return wire 5.19; 07c to 09b 5.22; 07 to 08 6.0; blank to power nozzle 7.5; blank to 08 8.4; blank edge to return wire 9.69 (9.85 at c_y max edge); blank front edge to lip 9.85 at c_y min.
- **Print notes:** 07 prints flat on Z, 07b on its X face, 07c flat; 09b qty 2, 09d qty 2; 10 stays ON HOLD (worm motor not arrived). 06 right-side 608-ZZ roller leg is unchanged. Spool dims (48 flange x 32 wide, bore 10) are assumed and the MK8 thread length (6.0) must be measured. the print coordinator handles print time and queue estimates.
- **Side profile drawing:** `wire_feed_side_profile.png` (main Y-Z view, plan view, zoom C pocket, zoom D under-pass).

## Preview Renders (Visually Verified)
- `project files
- `project files
- `project files
