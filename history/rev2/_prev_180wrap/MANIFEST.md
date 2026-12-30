# Desktop Wire EDM ,  Rev 2 Printable ABS STL Manifest

Generated: 2026-12-22
Directory: `project files (Rev 1 files left untouched in `project files)
Printer target: the designer's FT-5 (300 × 300 mm bed, 0.6 mm nozzle, ABS, support-free)

## 3D Assembly Verification Summary
- **Solid-to-solid overlaps (nominal):** **0.000 mm³** (ZERO collisions across all 12 Rev 2 STLs, 6 unchanged `01` corner plates, 7 active uncut 300 mm `2020` bars, uncut 300 mm `MGN12H` rails, `Tr8x2` leadscrews, NEMA 17s, couplers, acrylic tank, the print coordinator's top rim & bottom cradle, cutting wire, return wire, and ceramic bearing)
- **Wire plumbness & 180° U-wrap:** **0.000 mm** lateral X offset (**0.000°** plumb) from `08` MK8 nozzle (`X=165.0, Y=195.0, Z=95.0`) straight down to the front tangent of the single `608-2RS` ceramic bearing (`Ø22 × 7 mm` at `X=165.0, Y=206.0, Z=28.0`), wrapping 180° around the bottom and exiting vertically up along the rear tangent (`X=165.0, Y=217.0`, `12.0 mm` clear of the `09` J-arm stem)
- **2020 extrusion budget:** **7 of 8** uncut `300 mm` bars used (4 base perimeter + 1 X-beam + 1 rear wire column + 1 upper wire arm; **1 spare bar**, zero cuts required)
- **Right-side `608-ZZ` roller leg (`06`):** Bottom tangent of `608-ZZ` bearing sits at `Z = 20.00 mm` on `bar_R`; vertical leg clears the print coordinator's tank rim by **26.9 mm** across full Y travel
- **Usable machine travel:** **204 mm (X)** × **90 mm (Y)** (`c_x = 63..267 mm`, `c_y = 40..130 mm`); with a `Ø40 mm` test blank, **204 mm (X)** × **84 mm (Y)** collision-free against tank, J-arm stem, and vertical return wire leg (`22 mm` throat between cutting and return wire)
- **Key clearances:** `09` J-arm arch **+7.20 mm** above the print coordinator's tank rim (zero holes in acrylic tank); `09` stem **5.80 mm** inside tank rear wall; `07` dipper shelf **+17.00 mm** above ceramic bearing; `13` logic box exit comb **12.90 mm** below `11` power box lower tab

## Unchanged Already-Printed / Printing Parts (from Rev 1)
- `project files ,  **qty 6 total** (4 on bottom face `Z = -5..0` of base frame, 2 on upper wire C-arm joint `±X` faces). Note: rear `02` T-plate is replaced by `13_logic_board_tjoint_box_base_x1.stl`.

## Rev 2 STL Parts List (12 Files, All Verified PASS)

| # | Filename | Qty | Print Orientation BBox (mm) | Vol (cm³) | Est. ABS (g) | Verification | Key Rev 2 Upgrade |
|---|---|---:|---|---:|---:|---|---|
| 03 | `03_nema17_end_mount_x2.stl` | 2 | 44.0 × 67.0 × 52.0 | 23.96 | 13.7 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Side-mounted on 2020 T-slot; leaves top face 100% clear for uncut 300 mm MGN12H rail |
| 04 | `04_608zz_end_block_x2.stl` | 2 | 34.0 × 62.0 × 53.0 | 17.30 | 9.9 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Side-mounted matching bearing block; leaves top face 100% clear for uncut 300 mm MGN12H rail |
| 05 | `05_y_riser_integrated_nut_x1.stl` | 1 | 72.0 × 95.0 × 34.0 | 72.94 | 41.7 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Replaces old 05+06; integrated Tr8x2 nut flange; riser column offset 10 mm clear of screwY |
| 06 | `06_x_beam_right_roller_leg_x1.stl` | 1 | 64.0 × 20.0 × 105.0 | 41.07 | 23.5 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | NEW passive right-side support leg with Ø8.2 mm M8 clevis for 608-ZZ rolling on bar_R |
| 07 | `07_x_workpiece_dipper_arm_x1.stl` | 1 | 86.0 × 129.0 × 36.0 | 62.25 | 35.6 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Replaces old 05+07; integrated Tr8x2 nut, ribbed ABS drop arm, 2×M3 blank clamp + 45° wire V-notch |
| 08 | `08_upper_mk8_nozzle_holder_x1.stl` | 1 | 61.0 × 205.0 × 20.0 | 56.34 | 32.2 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Centered dead on 2020 bar centerline (0.0° plumb), drops MK8 tip to Z=95 mm right above waterline |
| 09 | `09_lower_j_arm_ceramic_guide_x1.stl` | 1 | 20.0 × 51.0 × 108.0 | 43.98 | 25.2 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Submerged J-arm hooking over rear tank rim (+7.2 mm clear, 0 tank holes) with Ø8.2 M8 clevis for single 608-2RS 180° U-wrap |
| 10 | `10_worm_motor_2020_mount_x1.stl` | 1 | 55.0 × 45.0 × 5.0 | 11.47 | 6.6 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Compatible worm motor mount on -X face of wire column (hold until motor arrives) |
| 11 | `11_power_board_vertical_box_base_x1.stl` | 1 | 100.1 × 83.6 × 47.0 | 78.46 | 44.9 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Zero-cantilever flat rear-column mount, 42 mm interior (caps + MOSFET heatsink), 3 vents, 4-wire zip-tie comb |
| 12 | `12_power_board_vertical_box_lid_x1.stl` | 1 | 89.6 × 69.6 × 9.0 | 18.75 | 10.7 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Splash-resistant drip-skirt lid for 11 with exit-comb relief |
| 13 | `13_logic_board_tjoint_box_base_x1.stl` | 1 | 89.6 × 94.1 × 33.0 | 72.17 | 41.3 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Zero-cantilever structural 5 mm T-plate back wall (3×M3 bar_Rr + 2×M3 col, 20 mm pitch), Pico USB, 5-wire comb |
| 14 | `14_logic_board_tjoint_box_lid_x1.stl` | 1 | 89.6 × 69.6 × 9.0 | 18.42 | 10.5 | PASS (wt, wc, 1 body, Z=0, 0 ovh) | Splash-resistant drip-skirt lid for 13 with USB & exit-comb reliefs |

## Preview Renders (Visually Verified)
- `project files
- `project files
