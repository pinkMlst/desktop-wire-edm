# CAD Files and 3D Printing Guide

All mechanical parts are generated parametrically in Python using `manifold3d`, `trimesh`, and `numpy`. The `stl/` directory contains the current, watertight, support-free print-ready meshes for Rev 3.8z9 assembly, r3_08c Rev 3.8w4, lower arm r3_09 Rev 3.8w, and the unified enclosure Rev 3.8z9.

## Print Material and Fastener Rules

- **Recommended material:** ABS for the unified enclosure (`r3_17a`/`r3_17b`, 170.58 g at 30% gyroid infill with 4 perimeters and an 8 mm outer brim, no supports) and structural/water-exposed parts. PLA is acceptable for dry low-temperature structural prototypes.
- **Structural joints (M3 captive nuts):** Never thread structural M3 bolts directly into plastic. All structural printed joints use M3 captive hex nuts with bolt stack-ups fitting within **M3 x 20 mm**. Captive-nut slots are designed at **5.80 to 5.90 mm across flats** (for standard ~5.43 mm M3 nuts). Print `stl/coupons/r3_m3_nut_slot_coupon_x1.stl` first to verify nut fit on your printer.
- **Enclosure self-tapping mounts:** All 16 base M3 pilot holes in `r3_17a` print at **2.6 mm diameter** with 0.4 mm entry chamfers (8.0 mm deep in the 12 board standoffs, 10.0 mm deep in the 4 lid T-junction posts) so M3 screws cut clean threads directly into ABS with no post-drilling. Lid clearance holes are 3.4 mm.
- **MK8 nozzle press-fit:** `r3_08c` uses a 6.2 mm across-flats hex pocket for the hardened steel MK8 nozzle. Print `stl/coupons/r3_test_mk8_nozzle_coupon_xface.stl` to verify press fit.

## Current STL Index

| STL File | Qty | Role |
| --- | ---: | --- |
| `01_2020_corner_plate_x8.stl` | 4 | Printed 2020 L corner joining plate, 60 x 60 x 5 mm |
| `02_2020_t_plate_x6.stl` | 6 | Printed 2020 T joining plate, 60 x 60 x 5 mm |
| `r3_03x_x_motor_mount_x1.stl` | 1 | X-axis NEMA 17 motor mount on gantry 2020 beam |
| `r3_03y_y_motor_mount_x1.stl` | 1 | Y-axis NEMA 17 motor mount on base 2020 rail |
| `r3_04y_y_rear_end_block_trimmed_x1.stl` | 1 | Y-axis rear leadscrew end block |
| `r3_05_y_left_riser_bridge_x1.stl` | 1 | Y-axis drive-side carriage riser bridge (MGN12H) |
| `r3_05b_y_nut_tower_x1.stl` | 1 | Y-axis Tr8x2 anti-backlash nut tower |
| `r3_07_stationary_u_table_x1.stl` | 1 | Workpiece U-table mounted to Y carriage |
| `r3_07b_edge_clamp_bar_x2.stl` | 2 | Workpiece edge clamp bars |
| `r3_07c_small_part_crossbar_x1.stl` | 1 | Optional crossbar for clamping small workpieces |
| `r3_08_moving_c_frame_carriage_x1.stl` | 1 | X-axis moving C-frame carriage (MGN12H) |
| `r3_08c_upper_nozzle_holder_x1.stl` | 1 | Upper MK8 nozzle holder with F3/F4 guide bearings (Rev 3.8w4, single straight cheek front and extended F4 slot) |
| `r3_08d_upper_arm_x1.stl` | 1 | Upper C-frame arm |
| `r3_08e_x_nut_tower_x1.stl` | 1 | X-axis Tr8x2 anti-backlash nut tower |
| `r3_08f_spool_cradle_x1.stl` | 1 | Supply wire spool cradle (51 mm inner gap, 5.6 mm dowel slots) |
| `r3_09_lower_underpass_arm_x1.stl` | 1 | Lower submerged underpass arm (Rev 3.8w, R 13.4 corner fillet) |
| `r3_09b_rear_abs_pulley_x2.stl` | 2 | Rear wire return pulleys |
| `r3_09d_ceramic_guide_sleeve_x1.stl` | 1 | Glued V-groove sleeve for the 608-2RS ceramic lower bearing |
| `r3_09e_inner_race_spacer_*.stl` | 2 (select size) | Adjustable inner-race spacers (1.0 to 5.4 mm in 0.4 mm steps) to true vertical wire |
| `r3_10_worm_takeup_bracket_x1.stl` | 1 | Direct-drive 5840-31ZY worm gear motor bracket (20 mm shaft pass-through) |
| `r3_10d_direct_drive_takeup_spool_x1.stl` | 1 | Direct-drive take-up spool (12 mm barrel, 18 mm flanges, 8 mm D-bore) |
| `r3_17a_unified_enclosure_base_x1.stl` | 1 | Unified 3-board ABS enclosure base (Rev 3.8z9, 58.2 mm outer enclosure depth: 12 mm perfboard standoffs, 10 mm Uno standoffs) |
| `r3_17b_unified_enclosure_lid_x1.stl` | 1 | Unified 3-board ABS enclosure lid (Rev 3.8z9: extended PWM tabs, +12 V busbar holes) |
| `r3_18_outside_corner_bracket_x1.stl` | 1 | Rear-left outside 2020 corner bracket |

## Removed Y idler (not current CAD)

Rev 3.8z7 removed the Y idler r3_06 from the current assembly. Its STL files, spacers, and spacer script are archived in [history/removed_y_idler_r3_06/](../history/removed_y_idler_r3_06/). The idler hardware was 2 rollers, 2 bolts, 2 nuts and 4 spacers. The rollers ran directly on the left 2020 extrusion, with no separate rail.

Without the idler, the U-table is supported only by the drive side r3_05. That is a one-sided cantilever, so the table is somewhat flimsy and cutting and flushing forces twist it. See issue #1.

## Removed resistor clip (not current CAD)

Rev 3.8z8 removed the r3_16 resistor clip and its M3x8 screw and M3 sliding T-nut. The clip STL, helper script, and retired code are archived in [history/removed_r3_16_resistor_clip/](../history/removed_r3_16_resistor_clip/). The 50 W resistor remains in place and needs a new hold-down; see [issue #9](https://github.com/pinkMlst/desktop-wire-edm/issues/9).

## Other CAD folders

- `prototype_thin_abs/`: thin prototype enclosure.
- `print_plates/`: current enclosure print plates.
- `analysis/`: clearance, stiffness, and build-check results.
- `scripts/`: current generators plus helper and check scripts.
- `../history/`: superseded revisions.

## Interactive 3D Viewer

Open `cad/viewer/wire_edm_rev35_x_gantry_viewer.html` in a local browser (or serve the `cad/viewer/` directory with `python3 -m http.server`) to inspect the assembly.

## Rebuilding STLs from Scripts

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r cad/scripts/requirements.txt
cd cad/scripts
python3 build_rev3.py
python3 enclosure37_unified.py
```
