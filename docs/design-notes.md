# Engineering Design Notes and Lessons Learned

Key mechanical, electrical, and DFM decisions recorded across Rev 3.3 through Rev 3.8z7 and Rev 3.8w4:

## Mechanical and Structural

- **Y-axis idler carriage (`r3_06`) removed in Rev 3.8z7:** The idler-side Y carriage was removed because it bound against the frame and twisted the drive side. Its hardware was 2 rollers, 2 bolts, 2 nuts and 4 spacers, and the rollers ran directly on the left extrusion with no separate rail. The files are in `history/removed_y_idler_r3_06/`. Without it, the Y table is supported only by the drive side (`r3_05`), a one-sided cantilever, so the table is somewhat flimsy and cutting and flushing forces twist it. The proposed fix is a second Y stepper and leadscrew on the idler side (dual-drive Y), cloned onto the CNC Shield V3 A slot with jumpers so GRBL needs no change. The screws must be parallel, and a skipped step racks the table, so square it against a hard stop.
- **M3 captive nuts everywhere structural:** Early testing showed self-tapping into structural plastic strips under load. Every structural printed joint now uses M3 captive hex nuts (5.80 to 5.90 mm AF slots for ~5.43 mm nuts) with bolt stack-ups within M3 x 20 mm. Self-tapping is reserved strictly for light board/lid mounts in the enclosure.
- **Direct-drive 12 mm take-up spool (`r3_10d`):** An earlier 4:1 printed spur-gear reducer (Rev 3.7) was removed in favor of a tiny 12 mm barrel / 18 mm flange direct-drive spool on the 5840-31ZY 60 RPM worm gear motor plus a 12 V PWM speed controller. Opening the `r3_10` bracket shaft bore to 20.0 mm lets the spool slide straight through during assembly.
- **Lower underwater wire guide (`r3_09`):** Replaced dual retainer flanges with a single glued outer-race V-groove sleeve (`r3_09d`) on the 608-2RS full ceramic bearing, paired with modular inner-race spacers (`r3_09e`, 1.0 to 5.4 mm) so vertical wire alignment can be dialed in without reprinting the lower arm. Rev 3.8w adds a large R 13.4 mm corner fillet to strengthen the rear-pulley channel.
- **Upper nozzle wire entry (`r3_08c`):** Press-fit MK8 0.4 mm hardened steel nozzle (6.2 mm AF hex boss) with two F693ZZ flanged bearings on M3 axles (one fixed, one slotted in Rev 3.8w) to control wire entry angle and ensure reliable electrical contact. In Rev 3.8w3 the F4 slot was extended rearward to Y 175.00 so the axle can sit directly below F3. Rev 3.8w4 makes the cheek front one straight line, tangent to the F3 ear and the R 4 bottom corner, with a minimum wall of 2.52 mm.
- **Supply spool cradle (`r3_08f`):** Widened to a 51 mm inner gap for 45 mm spools, located on the carriage saddle with 2x 5x16 mm steel dowel pins in 5.60 mm chamfered open slots.

## Unified 3-Board ABS Enclosure (`r3_17a` / `r3_17b`, Rev 3.8z9)

- **Consolidation:** Replaced three separate enclosures (`r3_11`-`r3_15`) with a single 180.0 x 86.0 x 58.2 mm (width x height x depth) unified ABS enclosure (170.58 g at 30% gyroid, support-free) mounted on the rear 2020 columns.
- **Perfboard spacing and clearances:** Both 5x7 cm perfboards use measured **64 x 40.5 mm** mounting hole spacing on **12.0 mm standoffs** (7.0 mm OD with 1.5 mm root fillets) for generous under-board wire routing; the Uno/CNC Shield remains on 10.0 mm standoffs. All 16 base M3 pilots print at **2.6 mm** (8.0 mm deep for boards, 10.0 mm deep for lid T-junction posts) for direct ABS threading with no drilling.
- **High-voltage separation:** Rotating the Power perfboard 180 degrees puts the MOSFET heatsink at the top (21.1 mm below the lid underside) and keeps a minimum **11.28 mm** air gap between power/+12 V conductors and Logic board components, with insulating bay dividers and slotted wire pass-throughs. The two 18 mm tall 4.7 uF film capacitors clear the lid underside by 20.6 mm.
- **PWM controller and USB access:** The 12 V PWM speed controller sits inside the Logic bay with a lowered partition so it fits in both 180-degree orientations (retaining tabs in the lid, external knob). The Pico micro-USB port exits through a stepped top-wall opening merged with the X-stepper slot (plug clears the X carriage zone by >9 mm), and the Uno USB-B exits cleanly through the bottom wall.
- **Lid fasteners:** Four lid screws sit at divider T-junctions (two top, two bottom) rather than four along the top, backed by the internal partitions. Zip-tie slots were removed in favor of lid cable-pinch tabs.

## Electronics and Firmware

- **Active-LOW Feed Hold isolation:** An SR5200 Schottky diode between Pico `GP11` (cathode/stripe) and CNC Shield `Hold` (anode/plain) lets the 3.3 V Pico safely pull the 5 V Uno input LOW without back-feeding 5 V into the RP2040.
- **Known limitation (Hold auto-resume):** GRBL 1.1 latches Feed Hold until a `~` Cycle Start command or physical Resume input is asserted; future firmware can drive Resume from a second Pico GPIO.
