# Desktop Wire EDM (Rev 3.8z6)

An open-source, 3D-printed desktop wire electrical discharge machine (wire EDM) built around a 2020 V-slot aluminum frame, MGN12H linear rails, an Arduino Uno + CNC Shield V3 running GRBL 1.1, and a Raspberry Pi Pico (RP2040) running MicroPython for 20 kHz spark generation and short-circuit feed-hold control.

> **Status: Work-in-progress prototype.** The machine has been assembled, wired, and motion-calibrated (~139 x 92 mm usable XY travel). The unified 3-board ABS enclosure (Rev 3.8z6) and upper nozzle wire-entry geometry (Rev 3.8w) are actively being finalized and tested. Expect tolerances and fit details to evolve.

![Desktop Wire EDM Assembly Overview](docs/drawings/assembly_overview.png)

## Safety Warning

This project combines **60 V DC power electronics**, **high-energy capacitive sparks**, and **water dielectric**:

- **GFCI protection required:** Plug the 60 V DROK power supply and every bench mains adapter into a UL-listed 15 A GFCI outlet or inline GFCI plug adapter.
- **Check the DROK mains selector:** The 0-60 V 8 A DROK supply ships set to **220 V AC**. Flip the side selector switch to **110 V AC** (for North America) before plugging it in.
- **Live MOSFET tab:** The IRFP250N TO-247 metal tab and mounting bolt are electrically connected to Drain (up to 60 V). Keep the heatsink and mounting bolt electrically isolated from the aluminum frame.
- **Capacitor discharge:** The 9.4 uF film capacitor bank can hold a charge after power-off. Verify 0 V across the cap bank before touching the spark loop.
- **Sparks and dielectric fluid:** Operate only with the cutting zone submerged or flushed with deionized (DI) water. Never use flammable fluids. Keep hands clear of moving wire, spools, and lead screws.

## System Overview

| Subsystem | Implementation |
| --- | --- |
| **Frame** | 2020 V-slot aluminum extrusion (4 x 300 mm) with 3D-printed ABS/PLA brackets |
| **XY Motion** | 2x MGN12H 300 mm linear rails, Tr8x2 lead screws with anti-backlash nuts, 2x NEMA 17 (59 Ncm) |
| **Motion Controller** | Arduino Uno R3 + CNC Shield V3 + 2x A4988 (1/16 microstep, GRBL 1.1) |
| **Usable Travel** | ~139 x 92 mm usable (~145 x 98 mm measured physical travel) |
| **Spark Power Stage** | DROK 0-60 V 8 A PSU, 50 W 10 ohm charge resistor, 2x 4.7 uF 250 V film caps (9.4 uF), IRFP250N MOSFET, SR5200 freewheel diode |
| **Gap Controller** | Raspberry Pi Pico (MicroPython): 20 kHz 20% duty PWM on GP10 -> TC4420EPA 12 V gate driver; 23:1 ADC dividers on GP26/GP27; active-LOW Feed Hold on GP11 via SR5200 diode |
| **Wire Path** | 0.25 mm brass wire (or copper starter wire), MK8 0.4 mm hardened steel upper nozzle + 2x F693ZZ guide bearings, 608-2RS full ceramic lower guide bearing, 12 V 5840-31ZY worm gear motor with PWM speed controller and direct-drive 12 mm spool |
| **Dielectric** | Clear 3 mm cast acrylic tank sealed with aquarium silicone, 12 V submersible pump (240 L/h), mixed-bed DI resin |
| **Enclosure** | Unified 3-board ABS enclosure (`r3_17a` base + `r3_17b` lid, Rev 3.8z6) holding Logic/Pico, Power, Uno/CNC Shield, PWM speed controller, and +12 V lid busbar |

## Electrical Architecture

![Electrical and Signal Architecture](docs/drawings/wiring_schematic.png)

## Known Issues

- **Idler-side Y carriage (`r3_06`) binding:** The idler-side Y carriage (`r3_06_y_right_roller_yoke_riser_bridge_x1.stl` and its centered 608ZZ roller spacers) binds against the 2020 frame and twists the drive side (`r3_05`). The machine currently runs with the Y table supported by the drive side (`r3_05`) only while this is being fixed. The `r3_06` STLs are kept in `cad/stl/known-issues/` for reference, and its BOM hardware is marked `currently not installed, active issue`.
- **GRBL Hold auto-resume:** When Pico `GP11` pulls the CNC Shield `Hold` pin LOW on a wire short, GRBL enters Feed Hold and does **not** auto-resume when `GP11` releases. Send `~` (cycle start) over serial to resume, or wire a dedicated auto-resume pin (planned).
- **Limit switches:** Mechanical limit switches and XY-only GRBL homing are planned; the unified enclosure Y-stepper cable slot is already widened to pass limit-switch leads.

## Repository Structure

```
├── bom/                  # Bill of Materials (BOM.csv + BOM.md)
├── cad/
│   ├── scripts/          # Parametric Python CAD scripts (manifold3d + trimesh)
│   ├── stl/              # Current print-ready STLs (Rev 3.8 / Enclosure Rev 3.8z6)
│   │   ├── coupons/      # Calibration test coupons (M3 nut slot, MK8 nozzle fit)
│   │   └── known-issues/ # Idler-side Y carriage (r3_06, currently not installed)
│   ├── viewer/           # Standalone interactive 3D HTML viewer + scene JSON
│   ├── MANIFEST.md       # Revision history and STL manifest
│   └── README.md         # Print orientations, fastener rules, and rebuild guide
├── docs/
│   ├── build-guide.md    # Sub-assembly build instructions
│   ├── wiring.md         # Pinouts, power loop, perfboard layout, and wire routing
│   ├── calibration.md    # GRBL settings, axis directions, wire alignment, spark tuning
│   ├── design-notes.md   # Engineering decisions, tolerances, and lessons learned
│   └── drawings/         # Code-generated renders, schematics, and technical drawings
└── firmware/
    ├── pico/             # MicroPython spark/gap controller (main.py)
    └── grbl/             # GRBL 1.1 settings and serial config script
```

## Quick Start

1. **Review the BOM:** See [bom/BOM.md](bom/BOM.md) and [bom/BOM.csv](bom/BOM.csv) for all mechanical, electrical, and dielectric parts.
2. **Print the parts:** Follow [cad/README.md](cad/README.md) for ABS/PLA print rules (M3 captive nuts at 5.8-5.9 mm AF, M3x20 max stack-up, 2.6 mm self-tapping enclosure pilots). Start with the fit coupons in `cad/stl/coupons/`.
3. **Assemble sub-assemblies:** Follow [docs/build-guide.md](docs/build-guide.md) in order (tank, frame, Y axis, X gantry, wire path, enclosure).
4. **Wire and verify safely:** Follow [docs/wiring.md](docs/wiring.md). Always verify 12 V gate drive with the 60 V supply OFF before enabling high voltage.
5. **Flash firmware and calibrate:** Flash MicroPython and [firmware/pico/main.py](firmware/pico/main.py) to the Pico, configure GRBL 1.1 using [firmware/grbl/grbl_settings.txt](firmware/grbl/grbl_settings.txt), and run the checks in [docs/calibration.md](docs/calibration.md).

## Licensing

This repository uses three standard open-source licenses tailored to each artifact type:

- **Code, Firmware, and CAD Scripts** (`firmware/`, `cad/scripts/`): [MIT License](LICENSE-MIT)
- **Hardware Designs and 3D Models** (`cad/stl/`, `cad/viewer/`): [CERN-OHL-S-2.0](LICENSE-CERN-OHL-S-2.0)
- **Documentation, BOM, and Drawings** (`README.md`, `docs/`, `bom/`): [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0)
