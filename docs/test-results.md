# Test Results

Results recorded from the assembled machine. Values marked "about" are measured approximations, not certified metrology.

## Motion test

| Check | Result |
| --- | --- |
| Steps/mm | Corrected to **1600** on X and Y. Calculation: 200 steps/rev x 16 microsteps / 2 mm lead = 1600. An earlier helper script still had 100 steps/mm, which made commanded moves the wrong length. |
| Measured physical travel | About **145 mm X** by **98 mm Y** |
| Usable travel | About **139 mm X** by **92 mm Y** |
| GRBL soft limits currently stored | `$130=150`, `$131=110`, which are larger than the measured travel. Setting them to the measured travel is an open TODO. |
| Rectangle sweep | A rectangle sweep at **F200** completed in **139 s** |
| Axis directions | +X moves the C-frame toward the Y motor. +Y moves the U-table away from the Y motor. |

## Spark controller, high-voltage supply off

With the 60 V DROK supply off, the Pico reported a **0.6 V offset**. The firmware treats readings below `MIN_HV` (15 V) as "no HV" and does not pulse the gate, so this offset does not start sparks. It is recorded so later ADC checks can subtract or account for it.

## Not yet recorded

- A finished cutting test with dielectric flow and measured kerf.
- Limit-switch homing (switches are not installed yet).
- Dual-drive Y (proposed, not built).
