# GRBL 1.1 Motion Controller Configuration

The XY stage runs standard **GRBL 1.1** on an Arduino Uno R3 with a CNC Shield V3 and two A4988 stepper drivers (X and Y).

## Hardware Jumpers

- Install all three microstepping jumpers (`MS1`, `MS2`, `MS3`) under both the X and Y A4988 sockets for **1/16 microstepping**.
- Set A4988 Vref appropriately for the 59 Ncm NEMA 17 steppers before running long cuts.

## Applying Settings

```bash
python3 firmware/grbl/grbl_config.py /dev/ttyACM0
```

Or paste the `$` commands from `grbl_settings.txt` into your preferred GRBL sender (Universal Gcode Sender, Candle, or a 115200 baud serial terminal).

## CNC Shield Pin Notes

- **Feed Hold (`Hold`):** Driven active-LOW by Pico `GP11` through an SR5200 Schottky diode (plain end at `Hold`, striped end at `GP11`). GRBL does not auto-resume when `Hold` releases; send `~` to resume.
- **5 V Output:** The yellow `5V` pin on the CNC Shield feeds Raspberry Pi Pico `VSYS`.
- **Probe (`SCL` / `A5`):** Available for future electrical wire touch-off probing.
