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

## Rev 2 STL Parts List (16 Files incl. wire-feed update, All Verified PASS)

| # | Filename | Qty | Print Orientation BBox (mm) | Vol (cm³) | Est. ABS (g) | Verification | Key Rev 2 Upgrade |
|---|---|---:|---|---:|---:|---|---|
| 03 | `03_nema17_end_mount_x2.stl` | 2 | 44.0 × 67.0 × 52.0 | 23.96 | 13.7 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Side-mounted on 2020 T-slot; leaves top face 100% clear for uncut 300 mm MGN12H rail |
| 04 | `04_608zz_end_block_x2.stl` | 2 | 34.0 × 62.0 × 53.0 | 17.30 | 9.9 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Side-mounted matching bearing block; leaves top face 100% clear for uncut 300 mm MGN12H rail |
| 05 | `05_y_riser_integrated_nut_x1.stl` | 1 | 72.0 × 95.0 × 34.0 | 72.94 | 41.7 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Replaces old 05+06; integrated Tr8x2 nut flange; riser column offset 10 mm clear of screwY |
| 06 | `06_x_beam_right_roller_leg_x1.stl` | 1 | 64.0 × 20.0 × 105.0 | 41.07 | 23.5 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | NEW passive right-side support leg with Ø8.2 mm M8 clevis for 608-ZZ rolling on bar_R |
| 07 | `07_x_workpiece_dipper_arm_x1.stl` | 1 | 86.0 × 129.0 × 36.0 | 62.25 | 35.6 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Replaces old 05+07; integrated Tr8x2 nut, ribbed ABS drop arm, 2×M3 blank clamp + 45° wire V-notch |
| 08 | `08_upper_mk8_nozzle_holder_x1.stl` | 1 | 63.0 × 204.1 × 20.0 | 41.59 | 23.8 | PASS (wt, wc, 1 body, 0 ovh) | REDESIGNED: plumb MK8 power nozzle + upper guide MK8; M6 threads clear above ABS so the 18 AWG ring terminal is clamped metal to metal between M6 washer and thin M6 nut |
| 08b | `08b_upper_supply_spool_holder_x1.stl` | 1 | 56.0 × 36.0 × 51.0 | 23.43 | 13.4 | PASS (wt, wc, 1 body, 0 ovh) | NEW: yoke under upper arm (2x M3 T-nut), M8x65 axle, felt + adjuster nut friction drag; supply wire drops plumb into guide nozzle |
| 09 | `09_lower_j_arm_ceramic_guide_x1.stl` | 1 | 84.0 × 118.5 × 20.0 | 32.01 | 18.3 | PASS (wt, wc, 1 body, 0 ovh) | REDESIGNED: 90-degree under-pass J-arm, hooks over rear rim (0 tank holes), single-lug D8.2 M8 clevis for the 608-2RS, fairlead slot, printed on its flat face |
| 09b | `09b_rear_abs_return_pulley_x1.stl` | 2 | 22.0 × 22.0 × 7.0 | 2.20 | 1.3 | PASS (wt, wc, 1 body, 0 ovh) | NEW: 22 OD x 7 grooved ABS pulley, 608-ZZ drop-in, turns the return wire up the rear wall (print qty 2 incl. spare) |
| 09d | `09d_front_bearing_retainer_flange_x2.stl` | 2 | 26.0 × 26.0 × 1.8 | 0.72 | 0.4 | PASS (wt, wc, 1 body, 0 ovh) | NEW: D26 x 1.8 flange, keeps wire on front 608-2RS (print 2) |
| 10 | `10_worm_motor_2020_mount_x1.stl` | 1 | 55.0 × 45.0 × 5.0 | 11.47 | 6.6 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | ON HOLD until the worm motor arrives. STL unchanged; mounted mirrored so it extends forward (origin X=155, Y=296.5, Z=205) on the rear column |
| 11 | `11_power_board_vertical_box_base_x1.stl` | 1 | 100.1 × 83.6 × 47.0 | 78.46 | 44.9 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Zero-cantilever flat rear-column mount, 42 mm interior (caps + MOSFET heatsink), 3 vents, 4-wire zip-tie comb |
| 12 | `12_power_board_vertical_box_lid_x1.stl` | 1 | 89.6 × 69.6 × 9.0 | 18.75 | 10.7 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Splash-resistant drip-skirt lid for 11 with exit-comb relief |
| 13 | `13_logic_board_tjoint_box_base_x1.stl` | 1 | 89.6 × 94.1 × 33.0 | 72.17 | 41.3 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Zero-cantilever structural 5 mm T-plate back wall (3×M3 bar_Rr + 2×M3 col, 20 mm pitch), Pico USB, 5-wire comb |
| 14 | `14_logic_board_tjoint_box_lid_x1.stl` | 1 | 89.6 × 69.6 × 9.0 | 18.42 | 10.5 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Splash-resistant drip-skirt lid for 13 with USB & exit-comb reliefs |


## Wire-Feed Assembly Update (2026-12-22, 90-degree under-pass, replaces the 180-degree wrap)
Previous 08/09 STLs and the old audit are kept in `_prev_180wrap`. Scripts: `build_wirefeed.py`, `scene_wirefeed.py`, `audit_wirefeed.py` (results in `audit_wirefeed.json`), `render_wirefeed.py`.
- **Overlaps:** 0.000 mm³ between all solids at the nominal pose. The only intersection is the intended wire kerf through the blank (wire_cut vs blank, 1.536 mm³).
- **Plumb:** 0.0000 mm lateral offset over 130.4 mm = 0.000 deg (supply, cutting wire and front tangent of the 608-2RS all at X=165, Y=195).
- **Y throat (cutting wire to return wire):** 46.2 mm, +24.2 mm (2.1x) over the old 22 mm. Net clear material behind the cut is 44.5 mm.
- **Travel:** Y 40..130 (90 mm, unchanged); X 63..267 (204 mm), 83..247 (164 mm) with an 80 mm wide blank.
- **Z:** return wire at Z=6.5; J-arm top Z=27.5; 57.5 mm clear under the blank; nozzle tip Z=95.0; cut height shelf to tip 31 mm; max blank thickness 28 mm (26 mm if fully submerged to waterline Z=90).
- **Usable workpiece envelope:** about 204 (X) × 44.5 (Y behind wire, about 40 for a closed contour) × 26 to 28 (Z) mm. Round 60 or 80 mm blanks do NOT fit; strips or laminations wide in X do.
- **Min gaps (mm):** stem to rim lip 0.30; J-arm to tank floor 0.93; return wire to rim 5.14; blank rear edge to return wire 4.04 (c_y=130); spool to 08 stem 5.0; spool to plate 10 6.9; yoke to corner plates 9.0; spool to take-up spool 24.4.
- **Print notes:** 09b qty 2 (one spare), 09d qty 2. the print coordinator handles print time and queue estimates. Spool dims (48 flange x 32 wide, bore 10) are assumed; MK8 thread length (6.0 assumed) must be measured.
- **Side profile drawing:** `wire_feed_side_profile.png`.

## Preview Renders (Visually Verified)
- `project files
- `project files
- `project files
