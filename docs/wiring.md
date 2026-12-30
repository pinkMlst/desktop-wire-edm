# Wiring Guide and Pinouts

> **Safety first:** Always power the 60 V DROK PSU through a 15 A GFCI outlet, verify the DROK mains selector is set to **110 V AC** (North America), and verify **12 V gate drive with the 60 V supply OFF** before enabling high voltage.

## System Block Diagram

![Electrical and Signal Architecture](drawings/wiring_schematic.png)

```mermaid
flowchart LR
    GFCI[15A GFCI Outlet] --> DROK[DROK 0-60V 8A PSU]
    GFCI --> PSU12[12V 2A UL Adapter]
    DROK -- +60V 18AWG --> R50[50W 10 Ohm Resistor]
    R50 --> HV[HV Node: 2x 4.7uF Caps + Workpiece +]
    HV -- Spark Gap in DI Water --> WIRE[0.25mm Brass Wire -]
    WIRE -- 18AWG --> DRAIN[IRFP250N Drain]
    DRAIN -- SR5200 Plain->Stripe --> HV
    DRAIN --> SRC[IRFP250N Source -> Star GND]
    HV -- 220k/10k 23:1 --> ADC1[Pico GP27 / ADC1]
    DRAIN -- 220k/10k 23:1 --> ADC0[Pico GP26 / ADC0]
    PICO[Raspberry Pi Pico] -- GP10 20kHz PWM --> TC[TC4420EPA 12V Driver]
    TC -- 10 Ohm + 10k PD --> GATE[IRFP250N Gate]
    PICO -- GP11 Stripe<-Plain SR5200 --> HOLD[CNC Shield Hold Pin]
    SHIELD[Uno + CNC Shield V3] -- Yellow 5V --> VSYS[Pico VSYS]
    PSU12 --> BUS12[+12V Lid Busbar]
    BUS12 --> TC
    BUS12 --> SHIELD
    BUS12 --> PUMP[12V DI Water Pump]
    BUS12 --> PWM[12V PWM Controller] --> WORM[5840-31ZY Take-Up Motor]
```

## 1. High-Voltage Spark Loop (18 AWG Silicone Wire)

Keep the high-current spark loop short, neat, and isolated from the aluminum frame:

1. **DROK `+` -> 50 W 10 ohm resistor** (located on the rear-left corner of the rear 2020 bar for heatsinking; needs a hold-down, see [#9](https://github.com/pinkMlst/desktop-wire-edm/issues/9)).
2. **50 W 10 ohm resistor output -> HV Node**, which connects together:
   - Both **4.7 uF 250 V polypropylene film capacitors** in parallel (9.4 uF total, other side to star GND).
   - **Workpiece (+)** lead (18 AWG red to workpiece clamp).
   - **SR5200 freewheel diode striped end (cathode)**.
   - **HV Sense** tap (to the 220k / 10k divider feeding Pico `GP27` / `ADC1`).
3. **Spark Gap:** Workpiece (+) across the DI water gap to the **0.25 mm cutting wire (-)**.
4. **Cutting Wire (-) -> IRFP250N Drain (middle leg)** (18 AWG black from the upper MK8 nozzle contact), which also connects to:
   - **SR5200 freewheel diode plain end (anode)**.
   - **Drain Sense** tap (to the 220k / 10k divider feeding Pico `GP26` / `ADC0`).
5. **IRFP250N Source (ground leg) -> Star GND** (also connected to DROK `-`, 12 V `-`, TC4420 GND, Pico GND, and Uno GND).

### IRFP250N MOSFET Pinout (TO-247, label facing you, legs down)

| Leg | Function | Connection |
| --- | --- | --- |
| **Left** | Gate | 10 ohm gate resistor from TC4420 output + 10k pull-down to GND |
| **Middle (and metal tab)** | Drain | Cutting wire (-) lead + SR5200 anode + Drain sense divider. **Tab and heatsink are live at 60 V!** |
| **Right** | Source | Star GND (capacitor negative U-jumper lands here on the Power perfboard) |

## 2. Logic Board (Raspberry Pi Pico + TC4420EPA + Sense Dividers)

| Signal | From | To | Notes |
| --- | --- | --- | --- |
| **5 V Logic Power** | CNC Shield V3 yellow `5V` pin | Pico `VSYS` | Powers Pico without needing USB plugged in |
| **Gate PWM** | Pico `GP10` | TC4420EPA Pin 2 (`IN`) | 20 kHz, 20% duty cycle |
| **12 V Gate Supply** | +12 V bus | TC4420EPA Pins 1 & 8 (`VDD`) | Decouple close to IC |
| **Gate Driver Out** | TC4420EPA Pins 6 & 7 (`OUT`) | 10 ohm -> IRFP250N Gate | Add 10k pull-down from Gate to GND |
| **Drain Sense** | IRFP250N Drain -> 220k / 10k divider | Pico `GP26` (`ADC0`) | 23:1 ratio (60 V -> 2.61 V) |
| **HV Sense** | HV Node -> 220k / 10k divider | Pico `GP27` (`ADC1`) | 23:1 ratio (60 V -> 2.61 V) |
| **Feed Hold** | Pico `GP11` (P-09) | SR5200 diode -> CNC Shield `Hold` | **Striped end (cathode) at GP11**, **plain end (anode) at Hold** (protects 3.3 V Pico from 5 V Uno pull-up) |
| **Common Ground** | Pico `GND`, TC4420 Pins 4 & 5 | Star GND | Must share ground with Uno, 12 V `-`, and DROK `-` |

## 3. Arduino Uno + CNC Shield V3

- **12 V stepper power:** Connect +12 V and GND from the 12 V distribution bus to the CNC Shield blue screw terminal.
- **Stepper headers:** X motor to `X` header, Y motor to `Y` header (with all three microstepping jumpers installed under both A4988s).
- **Hold:** Connects to Pico `GP11` via the SR5200 diode described above.
- **Probe:** CNC Shield `SCL` (`A5` on Uno) is reserved for optional electrical wire touch-off.

## 4. Two-Board Enclosure Layout Note

In the unified Rev 3.8z9 enclosure (`r3_17a`), the electronics are split across two 5x7 cm perfboards (64 x 40.5 mm mounting holes) separated by an insulating ABS partition:
- **Left bay (Logic):** Raspberry Pi Pico, TC4420EPA, sense dividers, and the 12 V PWM speed controller (external knob through lid).
- **Middle bay (Power):** Rotated 180 degrees so the IRFP250N MOSFET and heatsink sit at the top, with the two 18 mm tall 4.7 uF film capacitors and SR5200 below. Route the gate/sense twisted pairs cleanly through the bay divider wire slots.
- **Right bay (Motion):** Arduino Uno R3 + CNC Shield V3.

For historical reference on the original single-board perfboard prototype layout (showing the Row 12 side-by-side 220k/10k divider arrangement and TC4420 hookup):

![Perfboard Reference Layout](drawings/perfboard_layout.png)
