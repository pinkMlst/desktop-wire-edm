# Bill of Materials (BOM)

This BOM lists the parts used in the Rev 3.8z6 Desktop Wire EDM prototype. Verified prices were checked on vendor product pages in December 2026 (excluding tax and Otto Frei wire shipping). Items added during iteration without a recorded unit price or listing URL are marked `unverified price/link` or `TBD`.

## Cost Summary

| Subsystem | Lines | Verified Subtotal (USD) |
| --- | ---: | ---: |
| XY stage | 11 | $112.59 |
| Wire system | 7 | $65.19 |
| Spark generator | 13 | $171.44 |
| Dielectric | 4 | $52.23 |
| Test stock | 1 | $7.49 |
| Printed parts | 1 | $0.00 |
| **Total (37 lines, 30 priced)** | **37** | **$408.94** |

> **Note on unpriced lines:** Allow an additional ~$40 to $80 for unpriced consumables and hardware (ABS filament, M5 T-nuts/bolts, M8 axle bolts, DC PWM motor speed controller, 5x16 mm dowels, TO-247 heatsink, ring terminals, and Wago lever nuts) if you do not already have them on hand.

## Full Parts List

| Subsystem | Part | Qty Bought | Qty Used | Used In | Est. Line Cost (USD) | Vendor / Link | Status | Notes |
| --- | --- | --- | --- | --- | ---: | --- | --- | --- |
| XY stage | CNCYEAH MGN12H 300 mm linear rail with MGN12H carriage block | 2 | 2 | X and Y axes | $31.38 | [Amazon](https://www.amazon.com/dp/B09NNM6B91) | verified | One rail for X, one for Y (qty 2 x $15.69 = $31.38). |
| XY stage | Tr8x2 (2 mm lead) T8 lead screw, 300 mm (2 pcs with brass nuts) | 1 pack (2 pcs) | 2 | X and Y axes | $13.59 | [Amazon](https://www.amazon.com/dp/B095MD8B9G) | verified | 2 mm lead gives 1600 steps/mm at 1/16 microstepping. |
| XY stage | ReliaBot T8 anti-backlash spring-loaded nuts for Tr8x2 (2 pcs) | 1 pack (2 pcs) | 2 | r3_05b, r3_08e | $8.99 | [Amazon](https://www.amazon.com/dp/B08DJ7Y2GZ) | verified | Removes leadscrew backlash on both axes. |
| XY stage | NEMA 17 stepper motor, 59 Ncm (2 pack) | 1 pack (2 pcs) | 2 | r3_03x, r3_03y | $14.99 | [Amazon](https://www.amazon.com/dp/B0HFR4T6K8) | verified | One motor per axis. |
| XY stage | Dnyta 2020 V-slot aluminum extrusion, 300 mm (4 pcs) | 1 pack (4 pcs) | 4 | Base rails, gantry beam, uprights | $14.49 | [Amazon](https://www.amazon.com/dp/B0FQ5HB13P) | verified | Two base rails, one gantry beam, one cut into two short uprights. |
| XY stage | CNC Shield V3 with 4x A4988 drivers + Arduino Uno R3 + USB cable | 1 kit | 1 (2 drivers) | r3_17a enclosure | $18.47 | [Amazon](https://www.amazon.com/dp/B0HFCL17TC) | verified | GRBL 1.1 motion controller. Includes $2.00 shipping shown at purchase. |
| XY stage | 5 mm to 8 mm flexible shaft couplings (5 pcs) | 1 pack (5 pcs) | 2 | X and Y steppers to Tr8x2 | $5.69 | [Amazon](https://www.amazon.com/dp/B0GX1MVLDV) | verified | Joins each NEMA 17 shaft to its lead screw. |
| XY stage | M3 x 4 to 20 mm stainless socket head screw, nut, and washer kit (566 pcs) | 1 kit | various | Structural captive-nut joints, rails, enclosure | $4.99 | [Amazon](https://www.amazon.com/dp/B0CSFKDJTR) | verified | All structural printed joints fit within M3x20 mm. |
| XY stage | 608ZZ steel ball bearings (8x22x7 mm) for Y idler roller yoke | TBD | 2 | r3_06 Y idler carriage | TBD | Amazon (unverified) | removed with r3_06, active issue | Currently not installed, active issue: r3_06 was removed in Rev 3.8z7 after it bound against the frame and twisted r3_05; archived in history/removed_y_idler_r3_06. Exact pack price/link not verified. |
| XY stage | M8 x 35 mm / M8 x 25 mm bolts and nuts (bearing axles) | TBD | 1 (lower arm) + 2 (r3_06) | r3_09 lower arm (installed); r3_06 idler bolts removed in Rev 3.8z7 | TBD | Hardware / Amazon (unverified) | partially installed (r3_06 bolts removed with r3_06, active issue) | 1x M8x25 or M8x35 used on r3_09 ceramic bearing axle; 2x M8 bolts for r3_06 were removed with the idler. Exact pack price/link not verified. |
| XY stage | M5 T-nuts and M5 socket head bolts (2020 extrusion fasteners) | TBD | various | 2020 frame brackets, motor mounts, enclosure mount | TBD | Amazon (unverified) | unverified price/link | Used to secure printed brackets and motor mounts to 2020 V-slot extrusion. Exact pack price/link not verified. |
| Wire system | Grobet 30 AWG (0.25 mm) bare brass wire, soft temper, 1 oz (~90 ft, P/N 143.527) | 1 coil | consumable | Cutting electrode wire | $13.00 | [Otto Frei](https://www.ottofrei.com/products/jewelers-brass-round-wire-14-30-gauge?variant=47561630286038) | verified (shipping extra) | Primary EDM cutting wire. Shipping charged at checkout. Copper wire also usable for initial dry/wet testing. |
| Wire system | 12 V 60 RPM 5840-31ZY worm gear motor, double D shaft | 1 | 1 | r3_10 direct-drive take-up bracket | $22.99 | [Amazon](https://www.amazon.com/dp/B0DYMV8GPX) | verified | Drives the 12 mm barrel direct-drive take-up spool (r3_10d). |
| Wire system | DC PWM motor speed controller (12 V, side-mounted potentiometer + yellow knob) | 1 | 1 | r3_17a/r3_17b enclosure (controls 5840-31ZY) | TBD | Amazon (unverified) | unverified price/link | Adjusts wire feed speed; mounted inside Logic bay with external knob. Exact listing price/URL not verified. |
| Wire system | 608-2RS full ceramic bearing (8x22x7 mm) | 1 | 1 | r3_09 lower underwater wire guide | $8.99 | [Amazon](https://www.amazon.com/dp/B0GQM1Q6WF) | verified | Underwater lower guide; ceramic resists corrosion and electrically isolates the wire. Paired with glued r3_09d sleeve. |
| Wire system | MK8 hardened steel nozzles, 0.4 mm (5 pack) | 1 pack (5 pcs) | 1 | r3_08c upper nozzle holder | $7.59 | [Amazon](https://www.amazon.com/dp/B0C3CRFDPK) | verified | Upper wire guide and power-contact point (press-fit 6.2 mm AF hex boss). |
| Wire system | uxcell F693ZZ flanged ball bearings (3 mm ID x 8 mm OD x 4 mm, flange 9.5 mm, 20 pack) | 1 pack (20 pcs) | 2 | r3_08c upper nozzle holder (wire-guide bearings on M3 axles) | $12.62 | [Amazon](https://www.amazon.com/dp/B07Z3D32WJ) | verified | Sets wire entry angle into the upper MK8 nozzle on M3 axles (F3 fixed + F4 slotted). |
| Wire system | 5 mm x 16 mm steel dowel pins (for r3_08f spool cradle) | TBD | 2 | r3_08f spool cradle on r3_08 saddle | TBD | Hardware / Amazon (unverified) | unverified price/link | Locates supply spool cradle on carriage saddle. Exact pack price/link not verified. |
| Spark generator | Raspberry Pi Pico (RP2040) | 1 | 1 | Logic perfboard in r3_17a | $8.99 | [Amazon](https://www.amazon.com/dp/B08TZX8X9V) | verified | Runs MicroPython 20 kHz PWM + ADC short-circuit Feed Hold controller. |
| Spark generator | TC4420EPA MOSFET gate driver, DIP-8 (5 pack) | 1 pack (5 pcs) | 1 | Logic perfboard in r3_17a | $7.99 | [Amazon](https://www.amazon.com/dp/B0HNC1118D) | verified | Non-inverting 6 A peak gate driver on 12 V rail. |
| Spark generator | IRFP250N N-channel MOSFET, 200 V 30 A, TO-247 (5 pack) | 1 pack (5 pcs) | 1 | Power perfboard in r3_17a | $9.99 | [Amazon](https://www.amazon.com/dp/B0CBKD6J2G) | verified | Switches spark current. Metal tab is live at 60 V Drain. |
| Spark generator | SR5200 Schottky diode, 200 V 5 A (20 pack) | 1 pack (20 pcs) | 2 | Power board freewheel diode + Pico GP11-to-Hold diode | $5.99 | [Amazon](https://www.amazon.com/dp/B0FKBJL157) | verified | 1x across spark gap (stripe to Workpiece +), 1x between Pico GP11 (stripe) and CNC Shield Hold (plain). |
| Spark generator | 50 W 10 ohm aluminum housed wirewound power resistor (2 pack) | 1 pack (2 pcs) | 1 | Rear 2020 bar via r3_16_resistor_clip | $7.09 | [Amazon](https://www.amazon.com/dp/B0DFBGHB8K) | verified | Current-limiting charge resistor. Mount against aluminum extrusion/heatsink. |
| Spark generator | 4.7 uF 250 V polypropylene film capacitor (10 pack) | 1 pack (10 pcs) | 2 | Power perfboard in r3_17a | $8.97 | [Amazon](https://www.amazon.com/dp/B0GSZKF2HK) | verified | Two in parallel = 9.4 uF pulse energy bank (~18 mm tall on board). |
| Spark generator | 1% metal film resistor assortment, 1 ohm to 10 M ohm (500 pcs) | 1 kit | 6 | Logic perfboard (1x 10 ohm, 3x 10k, 2x 220k) | $7.97 | [Amazon](https://www.amazon.com/dp/B0D4QFB2WD) | verified | Gate resistor (10 ohm), gate pull-down (10k), and two 220k/10k (23:1) ADC sense dividers. |
| Spark generator | 5x7 cm double-sided perfboard prototype boards (15 pack) | 1 pack (15 pcs) | 2 | Logic board + Power board in r3_17a (64 x 40.5 mm holes) | $6.49 | [Amazon](https://www.amazon.com/dp/B0H3PPG6NP) | verified | One board for Pico/TC4420/dividers, one board for MOSFET/caps/diode. |
| Spark generator | DROK 0-60 V, 0-8 A adjustable DC power supply (AC input) | 1 | 1 | Bench HV spark supply | $70.99 | [Amazon](https://www.amazon.com/dp/B0B18MM1YZ) | verified | Ships set to 220 V AC; switch to 110 V AC before first power-up. |
| Spark generator | 12 V 2 A DC power adapter, 5.5x2.1 mm plug, UL listed | 1 | 1 | 12 V bus (TC4420, CNC Shield, pump, worm motor) | $9.99 | [Amazon](https://www.amazon.com/dp/B082VSGJ2G) | verified | Feeds +12 V lid busbar and star GND. |
| Spark generator | 18 AWG silicone wire, 10 ft red + 10 ft black | 1 pack | as needed | 60 V spark loop and high-current paths | $6.99 | [Amazon](https://www.amazon.com/dp/B0758BRM6J) | verified | Flexible silicone insulation for moving C-frame leads. |
| Spark generator | 15 A inline GFCI plug adapter, UL/cUL listed | 1 | 1 | Bench mains safety protection | $19.99 | [Amazon](https://www.amazon.com/dp/B0D499YWR4) | verified | Required safety protection for all mains-powered supplies near water. |
| Spark generator | TO-247 heatsink, ring terminals (0.88 mm), Wago 221-415 lever nuts, hookup wire | TBD | various | MOSFET cooling, lid +12 V busbar, power distribution | TBD | Amazon (unverified) | unverified price/link | Assorted wiring consumables and MOSFET heatsink. Exact prices/links not verified. |
| Dielectric | Clear cast acrylic sheet, 8x12 in, 3 mm (4 pack) | 1 pack (4 pcs) | 1 set | Stationary dielectric tank walls and floor | $13.99 | [Amazon](https://www.amazon.com/dp/B0BYSCZKPP) | verified | Cut and bonded into stationary dielectric tank. |
| Dielectric | Aqueon aquarium silicone sealant, 3 oz | 1 tube | 1 | Acrylic tank seams | $9.99 | [Amazon](https://www.amazon.com/dp/B0002ASD2U) | verified | Waterproof tank assembly. |
| Dielectric | 12 V mini submersible pump, 240 L/h, with 3.3 ft tubing | 1 | 1 | Dielectric flush circulation | $8.99 | [Amazon](https://www.amazon.com/dp/B0CJJJJY38) | verified | Includes tubing; flushes debris out of the cutting kerf. |
| Dielectric | Color-changing mixed-bed DI resin, 1 L | 1 L | as needed | Deionized water filtration | $19.26 | [Amazon](https://www.amazon.com/dp/B09MF269DL) | verified | Maintains low water conductivity for clean sparking. |
| Test stock | 0.25 mm stainless steel shim stock, 1x6 in (5 pack) | 1 pack (5 pcs) | consumable | Test cuts and stacked lamination trials | $7.49 | [Amazon](https://www.amazon.com/dp/B0GXVLH3FY) | verified | Calibration coupons and thin-sheet EDM testing. |
| Printed parts | ABS filament (1.75 mm) for enclosure and structural/heat-resistant parts | ~1 kg spool | ~550 g est. | All r3_* printed parts (enclosure alone is ~153 g) | TBD | Various (unverified) | unverified price/link | ABS recommended for enclosure and parts near water/warm motors; PLA acceptable for low-temp test parts. |

## Fastener and Printing Summary

- **Structural printed joints:** M3 captive hex nuts (5.8 to 5.9 mm across-flats printed slots for ~5.43 mm nuts) with bolt stack-ups kept within **M3 x 20 mm**.
- **Enclosure self-tapping mounts:** All 16 base M3 pilot holes print at **2.6 mm diameter** (8.0 mm deep for board standoffs, 10.0 mm deep for lid T-junction posts) so M3 screws cut their own threads directly into ABS without drilling. Lid clearance holes are 3.4 mm.
- **Active issue hardware:** The 608ZZ bearings and M8 axle bolts for the idler-side Y carriage (`r3_06`) are listed above as `removed with r3_06, active issue` because r3_06 was removed in Rev 3.8z7 and the machine runs on the drive side (`r3_05`) only.
