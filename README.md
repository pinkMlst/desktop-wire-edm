# Desktop Wire EDM

<p align="center">
  <img src="docs/images/render_full_machine.png" alt="Desktop Wire EDM full machine render, Rev 3.8z9" width="900">
</p>

<p align="center">
  <img alt="Status: work in progress" src="https://img.shields.io/badge/status-work%20in%20progress-orange">
  <img alt="CAD: Rev 3.8z9" src="https://img.shields.io/badge/CAD-Rev%203.8z9-blue">
  <img alt="Nozzle holder: Rev 3.8w4" src="https://img.shields.io/badge/nozzle%20holder-Rev%203.8w4-blue">
  <img alt="Code license: MIT" src="https://img.shields.io/badge/code-MIT-green">
  <img alt="Hardware license: CERN-OHL-S-2.0" src="https://img.shields.io/badge/hardware-CERN--OHL--S--2.0-green">
  <img alt="Docs license: CC BY-SA 4.0" src="https://img.shields.io/badge/docs-CC%20BY--SA%204.0-green">
</p>

An open-source, 3D-printed desktop wire electrical discharge machine. A 2020 V-slot frame carries MGN12H rails and Tr8x2 lead screws. Two 108 mm vertical 2020 columns at the rear of the base carry the X gantry beam, and the electronics enclosure mounts to the back of these columns. An Arduino Uno with a CNC Shield V3 runs GRBL 1.1 for X and Y. A Raspberry Pi Pico runs MicroPython to generate 20 kHz sparks and to pause motion when the wire shorts to the workpiece.

This repository is meant to be built on. It includes the current CAD, the source scripts, superseded revisions, drawings, firmware, wiring, the bill of materials, calculations, and test notes.

## Contents

- [Safety warning](#safety-warning)
- [Status](#status)
- [Gallery](#gallery)
- [Quick start](#quick-start)
- [System overview](#system-overview)
- [2020 frame](#2020-frame)
- [Bill of materials](#bill-of-materials)
- [Wiring](#wiring)
- [Code snippets](#code-snippets)
- [Known issues](#known-issues)
- [Repository layout](#repository-layout)
- [Changelog and roadmap](#changelog-and-roadmap)
- [Contributing](#contributing)
- [Licensing](#licensing)

## Safety warning

> **60 V, sparks, and EDM fluid.** This machine uses a 60 V DC supply, capacitive sparks, and water as the dielectric.
>
> - Plug the DROK supply and every mains adapter into a GFCI outlet or a UL-listed inline GFCI adapter.
> - The DROK 0-60 V supply ships set to **220 V AC**. Set the side selector to **110 V AC** before plugging it in, where that is the local mains.
> - The IRFP250N tab and its mounting bolt are connected to Drain, up to 60 V. Keep the heatsink isolated from the aluminum frame.
> - The 9.4 uF capacitor bank can hold charge after power-off. Confirm 0 V before touching the spark loop.
> - Use deionized water only. Never use a flammable fluid. Keep hands clear of the moving wire, spools, and lead screws.
> - Check the gate drive with the 60 V supply **off** before enabling high voltage.

## Status

**Work in progress.** The machine has been assembled, wired, and motion-tested. Measured travel is about 145 x 98 mm, and usable travel is about 139 x 92 mm.

Current CAD:

- Assembly scene: **Rev 3.8z9**, with the Y idler r3_06 and the r3_16 resistor clip removed.
- Upper nozzle holder r3_08c: **Rev 3.8w4**, with a single straight cheek front and the F4 slot extended to sit directly below F3. Printing now in Hyper PLA together with lower arm r3_09 Rev 3.8w.
- Lower arm r3_09: **Rev 3.8w**.
- Unified enclosure: **Rev 3.8z9**, 180.0 x 58.2 x 86.0 mm outer size (X width x Y depth x Z height).

See [CHANGELOG.md](CHANGELOG.md) for dated changes and [ROADMAP.md](ROADMAP.md) for open work.

## Gallery

| Full machine, rear | X gantry |
| --- | --- |
| ![Rear view](docs/images/render_full_machine_rear.png) | ![X gantry](docs/images/render_x_gantry.png) |

| Nozzle holder, Rev 3.8w4 | Enclosure open, Rev 3.8z9 |
| --- | --- |
| ![Nozzle holder](docs/images/render_nozzle_holder.png) | ![Enclosure open](docs/images/render_enclosure_open.png) |

| Nozzle holder drawing, Rev 3.8w4 | Enclosure drawing, Rev 3.8z9 |
| --- | --- |
| ![Nozzle drawing](docs/drawings/r3_08c_rev38w4.png) | ![Enclosure drawing](docs/drawings/r3_17_uno_depth_rev38z9.png) |

| Lower arm, Rev 3.8w | Perfboard layout |
| --- | --- |
| ![Lower arm](docs/drawings/lower_arm_rev38w.png) | ![Perfboard](docs/drawings/perfboard_layout.png) |

Renders are made from the current viewer scene with smooth shading and feature edges only. Earlier drawings are in [docs/drawings/archive/](docs/drawings/archive/).

## Quick start

1. Read the [bill of materials](#bill-of-materials) and [bom/BOM.csv](bom/BOM.csv).
2. Print the fit coupons in cad/stl/coupons/, then the current parts in cad/stl/. Print rules are in [cad/README.md](cad/README.md).
3. Assemble one sub-assembly at a time with [docs/build-guide.md](docs/build-guide.md).
4. Wire the machine with [docs/wiring.md](docs/wiring.md), with the 60 V supply off for the first checks.
5. Load [firmware/pico/main.py](firmware/pico/main.py) onto a Pico running MicroPython, apply [firmware/grbl/grbl_settings.txt](firmware/grbl/grbl_settings.txt), and follow [docs/calibration.md](docs/calibration.md).

## System overview

| Subsystem | Implementation |
| --- | --- |
| Frame | Four 300 mm 2020 V-slot base bars, one 300 mm X gantry beam, and two 108 mm vertical columns ([details](#2020-frame)), joined by 4 printed L corner plates, 6 printed T-plates, and 1 printed r3_18 outside corner bracket, using M3 sliding T-nuts |
| XY motion | 2x MGN12H 300 mm rails, Tr8x2 lead screws, anti-backlash nuts, 2x NEMA 17 |
| Motion controller | Arduino Uno R3 + CNC Shield V3 + 2x A4988 at 1/16 microstep, GRBL 1.1 |
| Travel | About 145 x 98 mm measured, about 139 x 92 mm usable |
| Spark stage | DROK 0-60 V supply, 50 W 10 ohm resistor, 9.4 uF film capacitors, IRFP250N, SR5200 |
| Gap controller | Raspberry Pi Pico: 20 kHz PWM on GP10, dividers on GP26/GP27, active-low Hold on GP11 |
| Wire path | 0.25 mm brass wire, MK8 nozzle, guide bearings on r3_08c, ceramic lower guide, direct-drive take-up |
| Dielectric | Cast acrylic tank, 12 V pump, mixed-bed DI resin |
| Enclosure | Unified 3-board ABS enclosure, r3_17a base and r3_17b lid, Rev 3.8z9; 180.0 x 58.2 x 86.0 mm (width x depth x height), 170.58 g ABS at 30% gyroid |
| Y support | Drive side r3_05 only. The idler side r3_06 was removed in Rev 3.8z7. |

## 2020 frame

The frame has seven extrusion pieces. Four full bars form the base, one full bar is the X gantry beam, and both vertical columns are cut from a sixth bar. Two 4-packs (eight 300 mm bars) were purchased, so two full bars remain as spares.

| Length | Qty | Role |
| --- | ---: | --- |
| 300 mm | 2 | Front and rear base bars (bar_F, bar_Rr) |
| 300 mm | 2 | Left and right side base bars (bar_L, bar_R) |
| 300 mm | 1 | X gantry beam (beam), carrying the X-axis MGN12H rail |
| 108 mm | 2 | Rear vertical columns (col_L, col_R), cut together from one 300 mm bar |
| 300 mm | 2 | Unused spare bars |

**Vertical columns.** In Rev 3.8z8 the two columns are each **108 mm** long. They stand on top of the rear base bar, from Z 20 mm to Z 128 mm, and the X gantry beam sits on their tops. Their centers are 130 mm apart, at X 85 mm and X 215 mm, leaving a 110 mm gap between them. Each column is 75 mm in from the nearest end of the rear bar, and its front and rear faces are flush with that bar (Y 320 to 340 mm).

The designer recalled these columns as about 120 mm long. The modelled length is 108 mm, and the prototype columns were cut to 108 mm. Measure between the top of the rear base bar and the underside of the X beam before cutting replacements.

The columns butt against the horizontal bars and are held by six printed 60 x 60 x 5 mm [02 T-plates](cad/stl/02_2020_t_plate_x6.stl): two at the front between the columns and the beam, two at the front between the columns and the rear base bar, and two at the rear between the columns and the rear base bar. Each T-plate uses five M3x10 bolts with M3 sliding T-nuts, three into the horizontal bar and two into the column. The X gantry rides on the beam above the columns. The unified electronics enclosure r3_17a mounts to the rear faces of both columns with four M3 bolts and sliding T-nuts, two per column. On the prototype, the clearance from the top of the lower T-plates to where the X carriage starts to obstruct was measured as about 89 mm.

See the [build guide](docs/build-guide.md#3-2020-v-slot-base-frame-and-uprights) for cutting and assembly steps.

## Bill of materials

The machine-readable list is [bom/BOM.csv](bom/BOM.csv). A prose version is [bom/BOM.md](bom/BOM.md). Prices are the recorded purchase prices where they were verified. **TBD** means the price or link is still unverified.


| Subsystem | Part | Qty used | Used in | Line total | Status |
| --- | --- | --- | --- | ---: | --- |
| XY stage | [CNCYEAH MGN12H 300 mm linear rail with MGN12H carriage block](https://www.amazon.com/dp/B09NNM6B91) | 2 | X and Y axes | $31.38 | verified |
| XY stage | [Tr8x2 (2 mm lead) T8 lead screw, 300 mm (2 pcs with brass nuts)](https://www.amazon.com/dp/B095MD8B9G) | 2 | X and Y axes | $13.59 | verified |
| XY stage | [ReliaBot T8 anti-backlash spring-loaded nuts for Tr8x2 (2 pcs)](https://www.amazon.com/dp/B08DJ7Y2GZ) | 2 | r3_05b, r3_08e | $8.99 | verified |
| XY stage | [NEMA 17 stepper motor, 59 Ncm (2 pack)](https://www.amazon.com/dp/B0HFR4T6K8) | 2 | r3_03x, r3_03y | $14.99 | verified |
| XY stage | [Dnyta 2020 V-slot aluminum extrusion, 300 mm (4 pcs)](https://www.amazon.com/dp/B0FQ5HB13P) | 6 bars (2 packs, 8 bars, bought; 2 spare) | Base rails (4 full bars), X gantry beam (1 full bar), and two 108 mm vertical columns (cut from 1 bar) | $28.98 (2 packs) | verified |
| XY stage | 2020 vertical extrusion columns, 108 mm | 2 x 108 mm | Rear base bar to X gantry beam (col_L and col_R); cut from one 300 mm bar above | Included | counted in 300 mm extrusion |
| XY stage | [CNC Shield V3 with 4x A4988 drivers + Arduino Uno R3 + USB cable](https://www.amazon.com/dp/B0HFCL17TC) | 1 (2 drivers) | r3_17a enclosure | $18.47 | verified |
| XY stage | [5 mm to 8 mm flexible shaft couplings (5 pcs)](https://www.amazon.com/dp/B0GX1MVLDV) | 2 | X and Y steppers to Tr8x2 | $5.69 | verified |
| XY stage | [M3 x 4 to 20 mm stainless socket head screw, nut, and washer kit (566 pcs)](https://www.amazon.com/dp/B0CSFKDJTR) | various | Structural captive-nut joints, rails, enclosure | $4.99 | verified |
| XY stage | 608ZZ steel ball bearings (8x22x7 mm) for Y idler roller yoke | 2 | history/removed_y_idler_r3_06 (r3_06 Y idler, removed in Rev 3.8z7) | TBD | removed with r3_06, active issue |
| XY stage | M8 x 35 mm / M8 x 25 mm bolts and nuts (bearing axles) | 1 (lower arm) + 2 (r3_06) | r3_09 lower arm (installed); r3_06 idler bolts removed in Rev 3.8z7 | TBD | partially installed (r3_06 bolts removed) |
| XY stage | [Printed 2020 L corner joining plate (01), 60 x 60 x 5 mm, 5 x 3.4 mm M3 holes](cad/stl/01_2020_corner_plate_x8.stl) | 4 | Underside of the four base frame corners | Included | printed; material covered by filament line |
| XY stage | [Printed 2020 T joining plate (02), 60 x 60 x 5 mm, 5 x 3.4 mm M3 holes](cad/stl/02_2020_t_plate_x6.stl) | 6 | 2 column-to-beam joints at front; 2 column-to-base joints at front; 2 column-to-base joints at rear | Included | printed; material covered by filament line |
| XY stage | [Printed r3_18 outside corner bracket, 6 mm thick L, 58 x 96 x 19.5 mm](cad/stl/r3_18_outside_corner_bracket_x1.stl) | 1 | Rear-left base corner, outside faces | Included | printed; material covered by filament line |
| XY stage | [M3 x 10 mm bolts for printed L corner plates and T-plates (50), and M3 x 12 mm bolts for r3_18 (4)](https://www.amazon.com/dp/B0CSFKDJTR) | 50 x M3x10 + 4 x M3x12 | 4 L corner plates, 6 T-plates, 1 r3_18 | Included | counted in existing M3 kit |
| XY stage | M3 sliding T-nuts for 2020 extrusion | 54 for frame plates and r3_18, plus other mounts | L corner plates (20), T-plates (30), r3_18 (4); also motor mounts, rails, and enclosure | TBD | unverified price/link |
| Wire system | [Grobet 30 AWG (0.25 mm) bare brass wire, soft temper, 1 oz (~90 ft, P/N 143.527)](https://www.ottofrei.com/products/jewelers-brass-round-wire-14-30-gauge?variant=47561630286038) | consumable | Cutting electrode wire | $13.00 | verified (shipping extra) |
| Wire system | [12 V 60 RPM 5840-31ZY worm gear motor, double D shaft](https://www.amazon.com/dp/B0DYMV8GPX) | 1 | r3_10 direct-drive take-up bracket | $22.99 | verified |
| Wire system | DC PWM motor speed controller (12 V, side-mounted potentiometer + yellow knob) | 1 | r3_17a/r3_17b enclosure (controls 5840-31ZY) | TBD | unverified price/link |
| Wire system | [608-2RS full ceramic bearing (8x22x7 mm)](https://www.amazon.com/dp/B0GQM1Q6WF) | 1 | r3_09 lower underwater wire guide | $8.99 | verified |
| Wire system | [MK8 hardened steel nozzles, 0.4 mm (5 pack)](https://www.amazon.com/dp/B0C3CRFDPK) | 1 | r3_08c upper nozzle holder | $7.59 | verified |
| Wire system | [uxcell F693ZZ flanged ball bearings (3 mm ID x 8 mm OD x 4 mm, flange 9.5 mm, 20 pack)](https://www.amazon.com/dp/B07Z3D32WJ) | 2 | r3_08c upper nozzle holder (wire-guide bearings on M3 axles) | $12.62 | verified |
| Wire system | 5 mm x 16 mm steel dowel pins (for r3_08f spool cradle) | 2 | r3_08f spool cradle on r3_08 saddle | TBD | unverified price/link |
| Spark generator | [Raspberry Pi Pico (RP2040)](https://www.amazon.com/dp/B08TZX8X9V) | 1 | Logic perfboard in r3_17a | $8.99 | verified |
| Spark generator | [TC4420EPA MOSFET gate driver, DIP-8 (5 pack)](https://www.amazon.com/dp/B0HNC1118D) | 1 | Logic perfboard in r3_17a | $7.99 | verified |
| Spark generator | [IRFP250N N-channel MOSFET, 200 V 30 A, TO-247 (5 pack)](https://www.amazon.com/dp/B0CBKD6J2G) | 1 | Power perfboard in r3_17a | $9.99 | verified |
| Spark generator | [SR5200 Schottky diode, 200 V 5 A (20 pack)](https://www.amazon.com/dp/B0FKBJL157) | 2 | Power board freewheel diode + Pico GP11-to-Hold diode | $5.99 | verified |
| Spark generator | [50 W 10 ohm aluminum housed wirewound power resistor (2 pack)](https://www.amazon.com/dp/B0DFBGHB8K) | 1 | Rear-left corner of the rear 2020 bar; hold-down needed | $7.09 | verified |
| Spark generator | [4.7 uF 250 V polypropylene film capacitor (10 pack)](https://www.amazon.com/dp/B0GSZKF2HK) | 2 | Power perfboard in r3_17a | $8.97 | verified |
| Spark generator | [1% metal film resistor assortment, 1 ohm to 10 M ohm (500 pcs)](https://www.amazon.com/dp/B0D4QFB2WD) | 6 | Logic perfboard (1x 10 ohm, 3x 10k, 2x 220k) | $7.97 | verified |
| Spark generator | [5x7 cm double-sided perfboard prototype boards (15 pack)](https://www.amazon.com/dp/B0H3PPG6NP) | 2 | Logic board + Power board in r3_17a (64 x 40.5 mm holes) | $6.49 | verified |
| Spark generator | [DROK 0-60 V, 0-8 A adjustable DC power supply (AC input)](https://www.amazon.com/dp/B0B18MM1YZ) | 1 | Bench HV spark supply | $70.99 | verified |
| Spark generator | [12 V 2 A DC power adapter, 5.5x2.1 mm plug, UL listed](https://www.amazon.com/dp/B082VSGJ2G) | 1 | 12 V bus (TC4420, CNC Shield, pump, worm motor) | $9.99 | verified |
| Spark generator | [18 AWG silicone wire, 10 ft red + 10 ft black](https://www.amazon.com/dp/B0758BRM6J) | as needed | 60 V spark loop and high-current paths | $6.99 | verified |
| Spark generator | [15 A inline GFCI plug adapter, UL/cUL listed](https://www.amazon.com/dp/B0D499YWR4) | 1 | Bench mains safety protection | $19.99 | verified |
| Spark generator | TO-247 heatsink, ring terminals (0.88 mm), Wago 221-415 lever nuts, hookup wire | various | MOSFET cooling, lid +12 V busbar, power distribution | TBD | unverified price/link |
| Dielectric | [Clear cast acrylic sheet, 8x12 in, 3 mm (4 pack)](https://www.amazon.com/dp/B0BYSCZKPP) | 1 set | Stationary dielectric tank walls and floor | $13.99 | verified |
| Dielectric | [Aqueon aquarium silicone sealant, 3 oz](https://www.amazon.com/dp/B0002ASD2U) | 1 | Acrylic tank seams | $9.99 | verified |
| Dielectric | [12 V mini submersible pump, 240 L/h, with 3.3 ft tubing](https://www.amazon.com/dp/B0CJJJJY38) | 1 | Dielectric flush circulation | $8.99 | verified |
| Dielectric | [Color-changing mixed-bed DI resin, 1 L](https://www.amazon.com/dp/B09MF269DL) | as needed | Deionized water filtration | $19.26 | verified |
| Test stock | [0.25 mm stainless steel shim stock, 1x6 in (5 pack)](https://www.amazon.com/dp/B0GXVLH3FY) | consumable | Test cuts and stacked lamination trials | $7.49 | verified |
| Printed parts | ABS filament (1.75 mm) for enclosure and structural/heat-resistant parts | ~568 g est. | All r3_* printed parts (enclosure alone is 170.58 g at 30% gyroid; outer size 180.0 x 58.2 x 86.0 mm) | TBD | unverified price/link |


Verified line total: **$423.43**, excluding tax and the brass-wire shipping charged at checkout. Unverified lines are not included in that total.

Still unverified:

- 608ZZ steel ball bearings (8x22x7 mm) for Y idler roller yoke
- M8 x 35 mm / M8 x 25 mm bolts and nuts (bearing axles)
- M3 sliding T-nuts for 2020 extrusion
- DC PWM motor speed controller (12 V, side-mounted potentiometer + yellow knob)
- 5 mm x 16 mm steel dowel pins (for r3_08f spool cradle)
- TO-247 heatsink, ring terminals (0.88 mm), Wago 221-415 lever nuts, hookup wire
- ABS filament (1.75 mm) for enclosure and structural/heat-resistant parts

## Wiring

```mermaid

flowchart LR
  DROK["DROK 0-60 V"] --> R50["50 W 10 ohm"]
  R50 --> HV["HV node and 9.4 uF bank"]
  HV --> WORK["Workpiece +"]
  WORK --> GAP["Spark gap"]
  GAP --> WIRE["Wire -"]
  WIRE --> DRAIN["MOSFET drain"]
  DRAIN --> SRC["MOSFET source"]
  SRC --> GND["Star GND"]
  PICO["Pico GP10 PWM"] --> TC["TC4420 gate driver"]
  TC --> GATE["MOSFET gate"]
  DRAIN --> ADC0["Divider 23:1 to GP26"]
  HV --> ADC1["Divider 23:1 to GP27"]
  PICO2["Pico GP11"] --> DIODE["SR5200 stripe at GP11"]
  DIODE --> HOLD["CNC Shield Hold"]
  UNO["Arduino Uno + GRBL"] --> SHIELD["CNC Shield V3"]
  SHIELD --> XMOT["X stepper"]
  SHIELD --> YMOT["Y stepper"]

```

![Wiring schematic](docs/drawings/wiring_schematic.png)

Pin details, the perfboard layout, and cable lengths are in [docs/wiring.md](docs/wiring.md).


## Code snippets

Pico pin setup, from [firmware/pico/main.py](firmware/pico/main.py):

```python

PULSE_FREQ_HZ = 20000     # 50 us period
DUTY_PCT      = 20        # 10 us on, 40 us off
DIV           = 23.0      # divider ratio
SHORT_RATIO   = 0.15      # avg drain/HV below this = wire shorted to work
MIN_HV        = 15.0      # below this the DROK is off: no pulses

gate = PWM(Pin(10)); gate.freq(PULSE_FREQ_HZ); gate.duty_u16(0)
hold = Pin(11, Pin.OUT, value=1)
adc_d = ADC(26); adc_hv = ADC(27)
led = Pin(25, Pin.OUT)

```

GRBL settings, from [firmware/grbl/grbl_settings.txt](firmware/grbl/grbl_settings.txt):

```text

$1=25        # Step idle delay (ms)
$100=1600    # X steps/mm
$101=1600    # Y steps/mm
$110=300     # X max rate (mm/min)
$111=300     # Y max rate (mm/min)
$120=20      # X acceleration (mm/s^2)
$121=20      # Y acceleration (mm/s^2)
$130=150     # X max travel (mm), measured physical about 145 mm
$131=110     # Y max travel (mm), measured physical about 98 mm

```

Jog and serial example, 115200 baud:

```text

$X              ; unlock if GRBL is in alarm
G21             ; millimetres
G91             ; relative moves
G1 X10 F200     ; jog X by 10 mm
G1 Y-5 F200     ; jog Y by -5 mm
?               ; status report
~               ; resume after a feed hold

```


## Known issues

- **Y idler side removed, table is somewhat flimsy.** Rev 3.8z7 removed r3_06 because it bound against the frame and twisted the drive side r3_05. The archived parts are in [history/removed_y_idler_r3_06/](history/removed_y_idler_r3_06/). The idler hardware was 2 rollers, 2 bolts, 2 nuts and 4 spacers, and the rollers ran directly on the left extrusion with no rail. Without the idler, the U-table is a one-sided cantilever supported only by r3_05, so cutting and flushing forces twist it. The proposed fix is a second Y stepper and leadscrew on the idler side (dual-drive Y). Clone Y onto the CNC Shield V3 A slot with jumpers, so GRBL needs no change. The screws must be parallel, and a skipped step racks the table, so square it against a hard stop. [#1](https://github.com/pinkMlst/desktop-wire-edm/issues/1).
- **Workpiece holding is open.** This is tied to the Y idler issue. The current holder is the r3_07 U-table with r3_07b edge clamp bars, plus the r3_07c small-part crossbar for small blanks. The table is only as stiff as the one-sided Y support, and small parts still need a repeatable clamp that stays clear of the wire and the dielectric. See [#2](https://github.com/pinkMlst/desktop-wire-edm/issues/2), linked from [#1](https://github.com/pinkMlst/desktop-wire-edm/issues/1).
- **GRBL Hold does not auto-resume.** When GP11 pulls Hold low, GRBL stays in Feed Hold after the short clears. Send a tilde to resume. GP12 auto-resume is open: [#6](https://github.com/pinkMlst/desktop-wire-edm/issues/6).
- **No limit switches yet.** Mechanical switches and printed mounts are [#3](https://github.com/pinkMlst/desktop-wire-edm/issues/3). XY-only homing is [#4](https://github.com/pinkMlst/desktop-wire-edm/issues/4). Pico touch-off on Probe/SCL is [#5](https://github.com/pinkMlst/desktop-wire-edm/issues/5).
- **Soft limits are larger than measured travel.** $130=150 and $131=110, while measured travel is about 145 x 98 mm. See [#7](https://github.com/pinkMlst/desktop-wire-edm/issues/7).
- **r3_05 drop leg stiffness.** The drive-side riser now carries the table alone. See [#8](https://github.com/pinkMlst/desktop-wire-edm/issues/8).
- **50 W resistor needs a hold-down.** Rev 3.8z8 removed the r3_16 resistor clip and its M3x8 screw and M3 sliding T-nut. The resistor remains on the rear-left corner of the rear bar, but its mounting ears do not line up with that bar's top slot. See [#9](https://github.com/pinkMlst/desktop-wire-edm/issues/9).

## Repository layout


```

cad/                 Current CAD: scripts, STLs, coupons, prototype enclosure, viewer
history/             Superseded revisions, snapshots, and the removed Y idler
firmware/            Pico MicroPython and GRBL settings
bom/                 BOM.csv and BOM.md
docs/                Build guide, wiring, calibration, calculations, tests, lessons
docs/drawings/       Current drawings, plus archive/ for earlier drawings
docs/images/         Code-made renders
CHANGELOG.md         Dated revision history
ROADMAP.md           Open TODO list
CONTRIBUTING.md      How to contribute
MAINTAINING.md       How a new revision is added

```


## Changelog and roadmap

- [CHANGELOG.md](CHANGELOG.md)
- [ROADMAP.md](ROADMAP.md)
- [docs/design-calculations.md](docs/design-calculations.md)
- [docs/test-results.md](docs/test-results.md)
- [docs/lessons-learned.md](docs/lessons-learned.md)
- [MAINTAINING.md](MAINTAINING.md)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Licensing

- Code, firmware, and CAD scripts: [MIT License](LICENSE-MIT)
- Hardware designs and 3D models: [CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0)
- Documentation, BOM, and drawings: [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0)
