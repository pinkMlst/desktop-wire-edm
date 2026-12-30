# Calibration and Commissioning

## 1. GRBL 1.1 Motion Settings

With NEMA 17 steppers (200 steps/rev), A4988 drivers at **1/16 microstepping**, and **Tr8x2** lead screws (2 mm lead):

```text
steps/mm = (200 * 16) / 2 = 1600 steps/mm
```

Verified settings (also in `firmware/grbl/grbl_settings.txt`):

| Setting | Value | Meaning |
| --- | --- | --- |
| `$100` | `1600` | X steps/mm |
| `$101` | `1600` | Y steps/mm |
| `$110` / `$111` | `300` | Max X/Y feed rate (mm/min) |
| `$120` / `$121` | `20` | X/Y acceleration (mm/s^2) |
| `$130` | `150` | X max travel (measured physical ~145 mm, usable ~139 mm) |
| `$131` | `110` | Y max travel (measured physical ~98 mm, usable ~92 mm) |
| `$1` | `25` | Step idle delay (ms) |

## 2. Axis Direction Verification

- **+X** moves the C-frame **toward the Y motor**.
- **+Y** moves the U-table **away from the Y motor**.

If an axis moves opposite to this convention, invert its direction bit in GRBL `$3` (or flip the 4-pin stepper plug with power OFF).

## 3. Wire Verticality and Tension

1. Thread 0.25 mm brass wire (or copper starter wire) from the supply spool (`r3_08f`) over the upper F693ZZ guide bearings (`r3_08c`), down through the 0.4 mm MK8 nozzle, around the lower 608-2RS ceramic bearing sleeve (`r3_09d`), back across the two rear ABS pulleys (`r3_09b`), and onto the 12 mm direct-drive take-up spool (`r3_10d`).
2. Use a small machinist square against the U-table to check wire verticality between the upper nozzle and lower ceramic guide. Swap the paired `r3_09e_inner_race_spacer_*.stl` spacers (1.0 to 5.4 mm in 0.4 mm steps) on the lower M8 axle until the wire is dead vertical.
3. Adjust the F4 slotted F693ZZ bearing on `r3_08c` so the wire contacts the MK8 nozzle cleanly without excessive drag.
4. Set the 12 V PWM speed controller knob to a slow, steady take-up rate.

## 4. Dry Electrical Commissioning (60 V OFF First!)

1. **Gate drive check (DROK OFF):** Power only the 12 V supply and Uno/Pico. Confirm on a multimeter or oscilloscope that the IRFP250N gate swings cleanly between **0 V and 12 V** at 20 kHz, 20% duty (only when HV > 15 V, or test by temporarily lowering `MIN_HV` during bench verification).
2. **Feed Hold check:** Start a slow dry jog in GRBL (`G1 X10 F10`). Touch the wire to the workpiece (or pull `ADC0` low with HV > 15 V). Verify the Pico LED turns solid ON, serial prints `hold`, and GRBL pauses. Separate the wire and send `~` over serial to confirm GRBL resumes.
3. **Low-voltage spark check:** Turn on the DROK PSU (via GFCI, 110 V selector verified) starting at **24 to 30 V** with DI water flushing the gap, then step up toward **50 to 60 V** while monitoring Pico serial telemetry (`HV`, `drain`, `ratio`) and resistor temperature.
