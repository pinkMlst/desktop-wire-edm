# Design Calculations and Rationale

Short calculations behind the current settings and part choices. Units are millimetres unless noted.

## Steps per millimetre

NEMA 17: 200 full steps per revolution.
A4988: 1/16 microstepping (all three microstep jumpers installed).
Tr8x2 lead screw: 2 mm travel per revolution.

```text
steps/mm = 200 * 16 / 2 = 1600
```

Both `$100` and `$101` are 1600. Using 100 steps/mm would scale every move by 16.

## Travel

| Axis | Stored GRBL max | Measured physical | Usable |
| --- | ---: | ---: | ---: |
| X | 150 mm (`$130`) | about 145 mm | about 139 mm |
| Y | 110 mm (`$131`) | about 98 mm | about 92 mm |

Usable travel is smaller than physical travel because of carriage, cable, and end clearances. Soft limits should match the measured travel so a commanded move cannot drive into a hard stop. That change is still open.

## Spark energy, order of magnitude

The capacitor bank is two 4.7 uF film capacitors in parallel, 9.4 uF.

Energy stored is `E = 0.5 * C * V^2`.

At 60 V:

```text
E = 0.5 * 9.4e-6 * 60^2 = 0.0169 J
```

At 30 V the stored energy is one quarter of that, about 0.0042 J. The 50 W 10 ohm resistor charges the bank and limits current from the DROK supply. Peak charge current at 60 V is about 60 / 10 = 6 A if the capacitors start at 0 V, and it falls as they charge.

## Sense dividers

Each sense input uses 220 kohm over 10 kohm:

```text
divider ratio = (220 + 10) / 10 = 23
```

The Pico ADC pin sees about 1/23 of the sensed voltage. Firmware multiplies the ADC reading by 23 to recover volts. A 60 V node becomes about 2.61 V at the pin, inside the 3.3 V ADC range.

## Short detection

The firmware compares average drain voltage with average HV voltage.

- Enter hold if the ratio stays below 0.15 for 20 ms.
- Leave hold only after at least 300 ms and a ratio above 0.45.
- If HV is below 15 V, stop pulsing.

The 0.6 V offset measured with the HV supply off is well below 15 V, so it stays in the "no HV" state.

## Upper nozzle entry angle, Rev 3.8w2

The shortened F4 slot on r3_08c gives an F4 axle travel of Y 170.40 to 174.00 mm (3.60 mm). With the retained 623 V-groove pulleys, the nozzle entry angle is 8.008 deg at Y 170.40 and 13.447 deg at Y 174.00.

A separate check with F693ZZ guide bearings (8 mm running diameter, 9.5 mm flange) found the bearings and wire clear at both ends. With 0.25 mm wire on the 8 mm running surface, the entry angle would be about 6.776 to 12.221 deg.

The slot was shortened because the forward half was not needed for the chosen adjustment range, and filling it leaves a solid cheek.

## Arm stiffness (from cad/analysis/stiffness.json)

These are beam estimates used to compare arm sections, not measured deflections.

| Member | Vertical deflection | Lateral deflection |
| --- | ---: | ---: |
| Upper arm r3_08d, landscape section | 4.3 um/N | 6.1 um/N |
| Upper arm r3_08d, portrait section | 1.7 um/N | 4.6 um/N |
| Lower arm r3_09, landscape under-pass | 5.7 um/N arm | 17.1 um/N |

The lower-arm bearing rise including stem rotation was estimated at 482 um/N for the landscape under-pass. That is why the lower arm and the r3_05 drop leg are stiffness concerns, and why r3_05 drop-leg stiffening is on the roadmap.

## Why the Y table is flimsy without the idler

Rev 3.8z7 removed r3_06. The U-table r3_07 is then supported only by the driven side r3_05. A one-sided support is a cantilever: cutting and flushing forces twist the table about the driven rail. The archived idler used 2 rollers, 2 bolts, 2 nuts and 4 spacers, and the rollers ran directly on the left 2020 extrusion with no separate rail. It bound and twisted the drive side, so it was removed rather than kept as a support.

Proposed replacement: a second Y stepper and leadscrew on the idler side (dual-drive Y), with the second motor cloned onto the CNC Shield V3 A slot by jumpers, so GRBL needs no change. The two screws must stay parallel. A skipped step on one side racks the table, so the table should be squared against a hard stop.
