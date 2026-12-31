# Changelog

Dated design history of the desktop wire EDM, newest first. Each entry is taken from [cad/MANIFEST.md](cad/MANIFEST.md), which remains the detailed engineering record (dimensions, checks, and file checksums). Superseded files live under [history/](history/).

Current CAD: **Rev 3.8z9** assembly (Y idler side and resistor clip removed) with the **Rev 3.8w4** upper nozzle holder r3_08c. The lower arm r3_09 remains **Rev 3.8w**.

## 2026-12-31: Rev 3.8w3 and Rev 3.8w4: r3_08c extended F4 slot and straight cheek front

- **Rev 3.8w3:** Extended the F4 adjustment slot rearward, changing the range from Y 170.40 to 174.00 into Y 170.40 to 175.00, so the rear end sits directly below F3. Replaced the curved upper cheek blend with a straight slope down to the vertical front edge. See the [Rev 3.8w3 drawing](docs/drawings/r3_08c_rev38w3.png).
- **Rev 3.8w4:** The cheek front is one straight line, tangent from the F3 ear to the R 4 bottom corner, with a 2.52 mm minimum wall. See the [Rev 3.8w4 drawing](docs/drawings/r3_08c_rev38w4.png).
- Entry angles are 8.008 to 14.931 deg with 623 pulleys and 6.776 to 13.708 deg with F693ZZ bearings and 0.25 mm wire.
- At the rear end, wire clearance is 1.25 mm with F693ZZ bearings but is tight (0.1 mm) with 623 pulleys.
- Rev 3.8w4 is accepted and is printing in Hyper PLA together with r3_09 Rev 3.8w.

## 2026-12-30: Rev 3.8z9: deeper enclosure for the Uno stack

- The enclosure is 10 mm deeper (outer depth 58.2 mm) so a 36 mm Uno + CNC Shield V3 + A4988 stack plus 5 mm of wire bend fits, with 42.2 mm from the Uno PCB to the lid.
- Kept the back plate, standoff heights (Uno 10 mm, Logic/Power 12 mm), board positions, PWM controller and 2.6 mm M3 pilots unchanged.
- Estimated ABS is 170.58 g at 30% gyroid infill (base 129.90 g, lid 40.68 g), with no supports. See the [depth drawing](docs/drawings/r3_17_uno_depth_rev38z9.png).

## 2026-12-30: Rev 3.8z8: resistor hold-down clip r3_16 removed

- Removed the r3_16 resistor clip and its M3x8 screw and M3 sliding T-nut from the current CAD, BOM, and build guide. Archived the clip STL and scripts in [history/removed_r3_16_resistor_clip/](history/removed_r3_16_resistor_clip/).
- Kept the 50 W resistor in its current position. It needs a new hold-down because its mounting ears do not line up with the rear bar slot. See [#9](https://github.com/pinkMlst/desktop-wire-edm/issues/9).
- Removing the clip also removed its overlap with the r3_18 outside corner bracket.
- Updated the viewer scene and rerendered the full machine views.

## 2026-12-30: Second extrusion pack and vertical column details

- Updated the BOM to two 4-packs of 300 mm 2020 extrusion (8 bars). Six bars are used and two full bars remain spare. The verified BOM total increases by $14.49, from $408.94 to $423.43.
- Documented the two 108 mm vertical columns in the BOM, README, and build guide. Both are cut from one 300 mm bar, leaving about 84 mm of offcut.

## 2026-12-30: Frame T-plates and corner brackets added to the BOM

Added the printed 2020 L corner plates, T-plates, r3_18 outside corner bracket, and their M3 bolts and sliding T-nuts to the BOM and the frame assembly steps. Corrected the earlier M5 frame-fastener description to match the CAD, and made the two joining-plate STLs available in cad/stl/.

## 2026-12-30: Public repository follow-up

Expanded the public repository so others can build on the design: all CAD source scripts and part STLs, the thin prototype enclosure, spacers, coupons and helper scripts, a history/ tree of superseded revisions, drawings, design calculations, test results, lessons learned, and the roadmap. The Y idler r3_06 is archived under history/removed_y_idler_r3_06/ because Rev 3.8z7 removed it from the current assembly.

## Dec 30 2026: Rev 3.8w2: r3_08c shortened F4 idler slot

the designer chose the shortened F4 slot. Edited canonical build_rev3.py; scene_rev3.py labels updated. Removed the forward half of the slot; that area is now solid.

## Dec 30 2026: Rev 3.8z7: Y-axis idler side removed; Power capacitors shown flat

Removed the unused Y idler side r3_06 at X about 10, as requested by the designer because of binding. Removed 13 scene items: r3_06, two 608ZZ rollers, two M8 bolts with separate heads, two M8 nuts and four r3_06d spacers.

## Dec 30 2026: Rev 3.8z6: 12 mm Logic and Power perfboard standoffs, 18 mm capacitors

Rev 3.8z6: only the Logic and Power perfboards moved another 2.0 mm toward the lid, onto 12.0 mm standoffs (backs at Y 355.2). These eight standoffs are 7.0 mm outside diameter with a 1.5 mm root fillet. The Uno/shield remain on 10.0 mm standoffs. The lid, rim, outer depth of 48.2 mm, PWM controller, lid-mounted +12 V bus and Uno...

## Dec 30 2026: Rev 3.8z5: 10 mm board standoffs, enclosure 4 mm deeper

Rev 3.8z5: all 12 board standoffs are 10.0 mm tall, with 7.0 mm outside diameter and a 1.0 mm root fillet. The Logic, Power, Uno/shield and PWM boards, all ports, partitions, lid bosses, bus bosses and lid moved 4.0 mm away from the fixed back plate. Board backs are at Y 353.2; the rim is Y 385.4. The PWM knob is now at X 106.5, Y...

## Dec 30 2026: Rev 3.8z4: power board rotated 180 degrees, perfboard mounts at 64 x 40.5

Power board rotated 180 degrees in its own plane about its centre. MOSFET and heatsink now at top, X 134.0..157.5, Z 111.0..131.0. Capacitors at bottom; all four terminals along the right edge beside Partition B. 50 W resistor remains outside on the rear bar.

## Dec 30 2026: Rev 3.8z3: zip ties removed, Partition A lowered for two-way PWM

All eight zip-tie posts and their slots removed, including the X stepper pair moved in Rev 3.8z2. Cable notches and lid pinch tabs retained as strain relief.

## Dec 30 2026: Rev 3.8z2: Pico micro-USB moved to the top wall

Left wall restored to solid by removing the Rev 3.8y side notch; lid lip restored there.

## Dec 30 2026: Rev 3.8z: ABS printing improvements and machine fit check

Restored through slots in all eight zip-tie posts: hexagonal, 3.0 wide, 1.6 straight sides with 45 degree roof and floor, centred Y 362.8. Six posts have 1.3 on each side. The two Y posts have 1.2 on the Uno side and are backed by the right wall on the outer side.

## Dec 30 2026: Rev 3.8y: left-wall Pico micro-USB access restored for troubleshooting

Current modelled Pico connector: X 76.75..84.25, Y 360.3..363.0, Z 134.0..139.6; centre X 80.5, Y 361.65, Z 136.8. The modelled connector, and the connector in the designer's earlier photos, faces the top wall (+Z).

## Dec 30 2026: Rev 3.8x: Y stepper slot moved to the Y driver motor header and widened for limit switches

the designer corrected the stepper cable locations: the cables plug into the 4-pin motor header beside each A4988 driver on the CNC Shield V3. The earlier position at Z 86.0 was based on the wrong pin location.

## Dec 30 2026: Rev 3.8w: r3_09 larger R 13.4 corner fillet, r3_08c solid rounded cheek with F4 adjustment slot, for review

r3_09: the designer noted there was more room at the rear-pulley channel corner. The earlier clearance calculation that set the R 2.0 limit was wrong: the existing R 2.0 fillet was actually 4.80 mm from the pulley flanges. New concave circular R 13.4 fillet at floor Z 4.0 / rear wall Y 283.0, X 144.7..160.0, centered at Y 269.6, Z 17.4. It...

## Dec 30 2026: Rev 3.8v: r3_08c F4 moved toward the column for an 8.0 deg nozzle entry, rounded cheek bottom, r3_09 stem rib ledge taper, for review

the designer tested Rev 3.8u and found the 1.50 deg entry not aggressive enough. He asked to move the idler toward the column so the wire wraps the column side of F4, and to round the cheek bottom like the F3 ear.

## Dec 30 2026: Rev 3.8u: r3_08c second upper pulley F4 for nozzle contact, r3_09 rear-pulley corner fillet, for review

Problem: the brass wire only touched the MK8 nozzle when pushed sideways, because the bore is wider than the wire. the designer asked for a second bearing above the nozzle so the wire snakes between two bearings and enters the nozzle at a slight angle, without moving the nozzle.

## Dec 30 2026: Rev 3.8t: r3_17a wire-routing slots in both bay dividers, for review

the designer requested grooves cut all the way to the back plate so wires can run behind the boards. DIVIDER_SLOTS in enclosure37_unified.py: slots open at the lid-side edge Y 369.4 and cut down to the back plate floor Y 343.2. Back plate itself is uncut.

## Dec 28 2026: Rev 3.8s: r3_10 direct-drive take-up bracket shaft bore opened to dia 20.0

the designer approved opening the shaft bore so the 18 mm r3_10d take-up spool can slide straight through the bracket without removing the spool from the motor shaft.

## Dec 28 2026: Rev 3.8r: r3_10 direct-drive take-up bracket updated for ABS printing

the designer approved the ABS red-team changes and measured the gearbox tapped holes at 7.0 mm deep.

## Dec 28 2026: Prototype: thin ABS concept enclosure, separate from Rev 3.8q

Folder: `_prototype_thin_abs/`. Built by `build_prototype_thin_abs.py` from the Rev 3.8q solids (enclosure37_unified.build_base / build_lid) by boolean thinning, so every interior feature stays where it was.

## Dec 28 2026: Rev 3.8q: PWM controller wholly inside the Logic bay, partition A restored, potentiometer offset to the +X board edge

Rev 3.8p problem: the PWM board spanned X 93.5 to 121.5 and crossed partition A; the base had partition A cut away from Y 363.8 to the rim over Z 99.2 to 145.2. Also the potentiometer was modeled at the centre of the board width, but the designer's photo shows it about 8 mm from one edge of the ~28 mm wide board; with the pot pointing +Z and...

## Dec 27 2026: Rev 3.8p: PWM controller moved inside the Logic bay, busbar studs moved, X stepper slot widened

the designer's measurements: PWM 16 mm thick; Logic board components rise about 5 mm from the breadboard; potentiometer dia 6.8 with only 5 mm of thread; nut + washer 2.4 mm; washer dia 11.4.

## Dec 27 2026: Rev 3.8o: take-up spool r3_10d shrunk to 12 mm barrel, 18 mm flanges

the designer asked the diameter of the take-up wheel and to make it as small as possible. Previous r3_10d: 28 mm barrel, 32 mm flanges.

## Dec 27 2026: Rev 3.8n corrected: PWM controller in r3_17c shallow housing on the outside of the lid

Photo re-read: the potentiometer is the metal knurled shaft on the left. The yellow rectangle on the right is a two-lead component soldered to the opposite PCB edge, kept as built. There is no knob. The earlier model had this backwards.

## Dec 27 2026: Rev 3.8m corrected: printable direct-drive take-up spool r3_10d

The restored `spool_take` was a placeholder tube with a 6.0 mm bore and no printable STL. No earlier printable direct-drive spool existed.

## Dec 27 2026: Rev 3.8n: PWM speed controller mounted on the r3_17b lid

the designer sent a photo of the red PWM motor controller with the side potentiometer and wrote that the lid should be updated so it can mount to the lid, placed wherever there is the best clearance.

## Dec 27 2026: Rev 3.8m: take-up restored to direct drive, Rev 3.7 spur gears removed

the designer (9:17 PM ET): "revert the gear motor mount to no spur gear style we had ealier". The last actual direct-drive design before the Rev 3.7 4:1 spur stage is Rev 3.6g: the take-up spool (28 mm OD barrel) sits directly on the +X shaft of the upright 5840-31ZY. No file, manifest entry or memory record shows a later built direct-drive...

## Dec 27 2026: Rev 3.8a:  glued ceramic retainer rings + adjustable inner-race spacers

`r3_09` lower arm unchanged (md5 40a2fa300dc1b700cfaca1afbe59b6a0). `r3_09b` unchanged.

## Dec 27 2026: Rev 3.8b:  continuous V between the ceramic retainer rings

Rev 3.8a rings had a straight lip bore and left a 1.00 mm straight-sided channel between the lips (X 149.5..150.5), and the lip bore was dia 22.50 (0.25 radial gap, equal to the wire diameter).

## Dec 27 2026: Rev 3.8c:  one glued ceramic guide sleeve replaces the two retainer rings

`r3_09` lower arm unchanged (md5 40a2fa300dc1b700cfaca1afbe59b6a0). `r3_09b` rear pulley unchanged. `r3_09e` spacers unchanged.

## Dec 27 2026: Rev 3.8d:  lower arm bearing bore moved rearward for a vertical cutting wire, captive-nut slots moved rearward

`r3_09_lower_underpass_arm_x1.stl` (md5 b9bf01ba3f9d811288c3e7df583e4829): front M8 bearing bore (dia 8.2) moved rearward 1.327 mm, from Y 181.000 to Y 182.327 (= YW 170.0 + sleeve wire-centre radius 12.327). Only the bore moved; the dia 20 boss and plate outline are unchanged (boss stays centred at Y 181.0). Bearing, sleeve, spacers,...

## Dec 27 2026: Rev 3.8e: Upper arm r3_08d support-free captive-nut slots

Problem: in the yrear print orientation (rear flange Y 292 flat on bed, -Y print-up), all 4 rear side-entry nut slots had flat 11.2 x 5.8 mm horizontal ceilings at z_p 5.2 mm, the 4 rear blind bolt bores had flat ceilings at z_p 6.5 mm, and the 4 nose nut slots had flat 2.8 mm ceilings at z_p 91.9 / 100.9 mm. Slicing with supports...

## Dec 27 2026: Rev 3.8h: Upper arm r3_08d nose nut slots back to flat rectangular roofs; X-Gantry views show current nozzle holder

the designer (Dec 27 2026): the nose bolts do not need the triangular slot roof; the earlier arm printed fine without it. Also the nozzle holder was not updated on the X-Gantry page.

## Dec 27 2026: Rev 3.8g: Upper arm r3_08d nose nut slots print at 5.80 mm AF (were 6.00 mm printed)

Finding (Rev 3.8f G-code, PrusaSlicer 2.8.1, 0.20 mm layers, yrear, supports off): the 4 nose nut slots have their across-flats direction vertical in print. Model floor print Z 86.05 / 95.05 and roof start 91.95 / 100.95 (5.90 mm). Printed floor 86.00 / 95.00 and last full-width layer top 92.00 / 101.00, so the printed full-width...

## Dec 27 2026: Rev 3.8f: Upper arm r3_08d nut slots tightened 6.10 -> 5.90 mm AF

Change: per the designer's coupon feedback ("5.9 at most"), tightened `ARM_CN_AF` in `build_08d()` from `6.10 mm` to `5.90 mm` across flats on all 8 captive-nut slots (4 rear flange, 4 nose).

## Dec 27 2026: Rev 3.8i: r3_08f spool holder dowel holes opened into slots

the designer: the X carriage holds the dowels too close to the vertical riser (the r3_08 hanger plate, Y 292..300) to put geometry in between. The closed dia 5.30 dowel bores in r3_08f left only a 0.85 mm front wall (bore front Y 300.85, tab front face Y 300.0).

## Dec 27 2026: Rev 3.8j: r3_08f spool holder dowel slots widened to 5.60 mm with lead-in chamfers

the designer agreed to widen the open dowel slots to 5.60 mm and add a small chamfer at each opening, since the dowels only constrain the holder.

## Dec 27 2026: Rev 3.8k: new r3_18 outside corner bracket, rear-left base corner

the designer asked for an outside corner bracket on the base corner where the X motor sits, for more vertical frame rigidity, not an inside corner bracket because the resistor sits on top. He approved the v3 plain full L by asking to print it with the r3_08f spool holder at 8:05 PM ET.

## Dec 27 2026: Rev 3.8l: r3_08f spool holder widened to a 51 mm inner gap for the designer's 45 mm spool

the designer: his wire spool is 45 mm wide. The Rev 3.8j holder had only 36 mm between its 6 mm arms (inner faces X 132 and 168). the designer approved widening it ("ok update it").

## Dec 26 2026: Rev 3.7: 4:1 printed gear reducer for the wire take-up

Ratio 4:1: 12T pinion `r3_10b` driving 48T geared spool `r3_10c`. Module 1.5 mm, 20 deg pressure angle, true involute flanks. Total circumferential backlash 0.28 mm (tooth thinning shared by both gears). Minimum mesh gap 0.12 mm, zero overlap.

## Dec 25 2026: Rev 3.6j: r3_08c nozzle holder rebuilt solid, no pinched neck

`r3_08c` is rebuilt additively: solid D-column (R 12.0 semicircle centred at Y 192.5, Z 98..188), top mating shelf X 138..162, Y 192.5..207.5, Z 180..188 matching the r3_08d nose, full-width lower nozzle boss (X 138..162, Y 164..192.5, Z 98..103.5, rounded front), and left pulley cheek (X 138..147.6) running from the R 7.0 pulley nose...

## Dec 25 2026: Rev 3.6i fix: straight tangent arm nose, rooted pulley cheek

`r3_08d`: the top ramp is one straight line from the rear flange (Y 292, Z 228), slope 0.225055, until it is tangent to the front nose crown. The horizontal plateau and S-wave from the earlier C1 blend are gone. The 3-sided rounded nose and the Rev 3.6h plan taper are unchanged.

## Dec 25 2026: Rev 3.6i: r3_08d nose blend and r3_08c rounded nose, pulley arc, underside fillet

`r3_08d`: the straight top ramp now leaves the nose crown at Y 192.5 with zero slope and joins the straight ramp at Y 220.5 with matching slope, so the convex kink at the nose seam is gone. The 3-sided rounded nose and the Rev 3.6h straight plan taper are unchanged.

## Dec 25 2026: Rev 3.6h: r3_08d straight plan taper from the nose to the rear flange

Replaced the stepped shoulder at Y 205..213 and the left motor-notch jog at Y 244..250 with one straight plan taper on each side, from the R 12.0 mm nose tangents at Y 192.5 to the rear flange front at Y 284.0.

## Dec 25 2026: Rev 3.6g: Annotated CAD Edits (Seamless 3-Sided r3_08d Nose, Unstepped Tapered Arm, Matched r3_08c + Press-Fit MK8 Boss, Lowered r3_10 + 3rd M3 Screw)

**Seamless 3-sided nose dome:** Front nose (`Y <= 192.5`, front tip `Y = 180.5`) half-revolved from the exact vertical-side (`Z 188.0..197.4`, `r = 12.0 mm`) + elliptical-arch (`Z 197.4..205.15`) cross-section on all 3 sides (`-X`, `+X`, `-Y`) with zero transition step.

## Dec 25 2026: Rev 3.6f: Y leadscrew nut bracket hole check, r3_08e check, M3 captive-nut slot coupon

Lower MK8 nozzle boss: Z 95.9 to 101.5, vertical height **5.6 mm**.

## Dec 24 2026: Rev 3.6: Full Structural 5.80 mm M3 Captive-Nut Audit & X-Gantry Redesign

**Zero bolts threading into plastic on structural joints.** Every structural printed joint uses M3 captive hex nuts: `5.80 mm` slot width across flats (calibrated on FT-5 Hyper PLA coupon for 5.43 mm AF / 6.27 mm AC / 2.4 mm thick M3 nuts), `2.80 mm` slot height, `3.3 mm` bolt clearance bore.

## Dec 24 2026: Rev 3.4: Y axis Option 2, square resistor, 5840-31ZY take-up, 12 V post bay, 2.75 PCB pilots

Y axis moved to bar_R (railY X 284..296), Y motor rear-right (motY Y 352..400), passive 608 roller leg r3_06 on bar_L. r3_03y, r3_04y, r3_06, r3_07 reused as-is. r3_05 and r3_05b mirrored left-right (new STLs). the print coordinator's r3_05b Rev 3.3i STLs in ../rev3_plate1 were left intact (byte-identical to a regeneration); mirrored 3.3i copies are...

## Dec 24 2026: Rev 3.5: upright 5840-31ZY, lower roller wire capture, tapered r3_08d nose, cradle dowels

5840-31ZY rotated -90 deg about X so the motor cylinder points straight up (Z 188..250). Shaft axis stays along X at (TK_Y 267.2, TK_Z 150); +X shaft carries the spool, -X shaft is the manual knob. r3_10 rebuilt: plate Y 240..292, Z 123..188, 4 x M4 at Y TK_Y +-14, Z TK_Z -11 and +29, nut pockets on +X; top flange cut back to Y 287.3...

## Dec 24 2026: Rev 3.5b: Uno enclosure fixes (r3_15a base, r3_15b lid)

USB-B windows (bay outer -X wall and partition wall): recentred on the real USB-B centre, world Y 403.4 (board y 38.1); opening 18.0 mm wide (Y 394.4..412.4), sill Z 4.5, straight sides to Z 21.0, 45 deg gable apex Z 30.0. A 16 x 14 mm plug overmold centred at Z 13.05 clears with 0 intersection; the same plug grown by 1.0 mm per side...

## Dec 24 2026: Rev 3.5c: M3 captive-nut slots where the U-table bolts to the Y carriage legs

Joint: the yellow U-table r3_07 (Z 33..41) is bolted up into the bottom of the orange carriage legs, 2 M3 per side. r3_05 leg on the right (bar_R side, X 236.8..243.8, bolts X 240.3) and r3_06 leg on the left (bar_L side, X 56.2..63.2, bolts X 59.7); bolts at Y CY0 -16 and CY0 +16 (142.75, 174.75). Table holes dia 3.4 with dia 6.5 x...

## Dec 24 2026: Rev 3.5c: stepper exit moved to the far +Y wall

the designer's photo shows the X and Y drivers and their 4-pin motor headers along the far +Y edge of the shield, so the stepper exit belongs on the +Y wall, not +X.

## Dec 24 2026: Rev 3.5d: captive-nut slots tightened to 5.60 wide

All four side-entry M3 captive-nut slots (2 in r3_05, 2 in r3_06) narrowed from 5.75 to 5.60 across flats (the designer's M3 nut 5.43 AF, so 0.17 total side clearance). build_rev3.py CN_AF = 5.60.

## Dec 24 2026: Rev 3.5e: X-Gantry review fixes (r3_10 mount, r3_08d nose, r3_08c solid single nozzle)

r3_10: the thin top lip (X 110..139.6, Y 287.3..292, Z 182..188, which was screwed up into r3_08d) is removed. New 7.5 mm thick mounting foot on the +X side of the side plate, X 134..158.5, Y 284.5..292, Z 172.5..183.5, flush on the r3_08 hanger front face (Y 292), with a 45 deg gusset under it (X 144.5..152, down to Z 165, 1.0 above...

## Dec 24 2026: Rev 3.5f: Y and X leadscrew nut brackets r3_05b and r3_08e

Starting state: the canonical r3_05b in rev3 was still the Rev 3.3h geometry (dia 3.4 flange holes, teardrop bore), mirrored in Rev 3.4. The Rev 3.3i Y bracket (dia 6.2 x 3.0 counterbores from the rear face, 2.6 pilots, 1.0 mm 45 deg gusset) only existed as ../rev3_plate1/r3_05b_rev33i_y_nut_bracket_x1.stl and the Rev 3.4 mirrored...

## Dec 24 2026: Rev 3.6b: rounded noses on r3_08d upper arm and r3_08c lower nozzle boss

**r3_08d upper arm:** ellipsoidal dome nose cut by intersection only (material removed, nothing added). Ellipsoid centre (X 150, Y 189.0, Z 188.0), semi-axes X 12.0, Y 9.5, Z 17.15. Tip stays at Y 179.5. The dome leaves the bottom front edge vertically and blends tangent into the top taper near (Y 185.7, Z 204.1). Everything behind Y...

## Dec 24 2026: Rev 3.6c: smooth rounded top on r3_08d upper arm

**r3_08d only.** r3_08c is untouched (md5 `2e59d49eedd9100b989b33cb318e5580`).

## Dec 24 2026: Rev 3.6d: r3_10 wide vertical mount on r3_08, slide-in 2020 M3 T-nut slots on r3_07

**r3_10 worm take-up bracket** stays a separate printed part from r3_08d. The old top-rear mounting flange (Y 284..292, Z 173.8..182.2, 2 x M3x16 at X 146 / 154.5, Z 178) is removed; it blocked straight +X access to the top-rear M4 gearbox bolt. New rear mounting flange on the right side: X 162..172, Y 287..292 (5.0 thick), Z...

## Dec 24 2026: Rev 3.6e: nose ellipse profile carried back along the r3_08d upper arm

**r3_08d only.** All other STLs are md5-identical to Rev 3.6d, including r3_08c (`2e59d49eedd9100b989b33cb318e5580`).

## Dec 23 2026: Slicer fix: long bridging on r3_05

Cause: the Tr8x2 flange clearance notch was a rectangular slot (23 x 4 x 6 mm, through the plate) whose flat ceiling printed as a 22 mm bridge in yfront orientation. The Rev 3 carriage r3_08 had the same notch (24 mm bridge).

## lowered enclosures, Dec 23 2026: Box bracket upgrade

Boxes (r3_13 Logic, r3_11 Power): world Z 85.2 to 142.8 for the box body (cavity Z 88 to 140), Z 79.7 to 148.3 including the lugs, bracket plate Z 62 to 148. Back walls flush at Y 340 (rear faces of col_L, col_R, beam). Both boxes were shifted X -6 from the old layout so the Power wing (X to 258.5) clears p04_X (X 260) and the Logic...

## undated, early Rev 3: What changed from Rev 3.2

See cad/MANIFEST.md for the details of this revision.

## undated, early Rev 3: Rev 3.3e update (carriage spool)

r3_08f spool cradle: print bbox 48 x 52 x 64.5 mm, 29.41 cm3, flat, 0 overhang flags, 0 bridge islands (offsets 0.17 and 0.23). Engineering bbox X 126..174, Y 300..352, Z 167..231.5. Fasteners: 2 M3 down into the saddle plate (X 137 and 163, Y 308.5), 2 M3 from the hanger front at X 141.5 and 158.5, Z 170, M8 x 60 axle with nylon-lock...

## undated, early Rev 3: Parts (build_rev3.py, 24 STL files)

See cad/MANIFEST.md for the details of this revision.

## undated, early Rev 3: Wire cut lengths (twist take-up and pad stubs included; add about 6 mm per end for strip and ring lug; Wago ends include the 11 mm insertion)

See cad/MANIFEST.md for the details of this revision.

## undated, early Rev 3: Motor mount upgrade (replaces the old 03_nema17_end_mount_x2.stl, now unused)

r3_03y: 8 mm motor plate, foot on the front cross bar (2 M3 into the front T-slot), leg on the left Y rail (2 M3 into its left T-slot). Closest real clearances (sampled, over 5 extreme poses): carY 26.5 mm, front-left corner plate 0.2 mm (0.5 mm lifted foot), railY 4 mm.

## undated, early Rev 3: Audits (all pass)

audit_rev3.py plate and small: nominal, 4 extremes, 101-pose grid: 0.000 mm3 real overlaps.

## undated, early Rev 3: Notes

Wago nut size follows the designer's figure of about 30 x 18 x 8.5 mm. Check against the real nuts before gluing.

## undated, early Rev 3: Rev 3.3g update (open-air anti-backlash nuts)

Both 3-piece brass Tr8x2 nuts (22 mm flange, barrel, spring, preload nut, 25 mm stack) hang in open air off the outer face of their tower. Modeled in scene_rev3.py with the 4 M3 flange bolts per axis (heads on the back of the tower wall).

## undated, early Rev 3: Rev 3.3h (Option A: 3-bolt Top/Left/Right, solid plates)

r3_05: lip pocket, 45 deg ramps and rear bolt-head channels removed; only the front trim to Y = cy - 22 remains; saddle plate Z 33..39 solid.

## 2026-12-30: Initial public release

First public release of the desktop wire EDM, based on the Rev 3.8z6 enclosure and Rev 3.8w nozzle holder, with firmware, wiring, and BOM.
