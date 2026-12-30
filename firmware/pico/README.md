# Raspberry Pi Pico Spark and Gap Controller (MicroPython)

`main.py` runs on a Raspberry Pi Pico (RP2040) under MicroPython. It generates the 20 kHz MOSFET gate PWM signal, monitors both the high-voltage supply and MOSFET drain voltage through 23:1 resistive dividers, and asserts an active-LOW Feed Hold signal to GRBL whenever the cutting wire shorts to the workpiece.

## Pinout

| Pico Pin | Function | Connection |
| --- | --- | --- |
| **GP10** | Gate PWM output (20 kHz, 20% duty) | TC4420EPA Pin 2 (input) |
| **GP11** | Feed Hold output (active LOW) | SR5200 diode **striped end (cathode)** at GP11, **plain end (anode)** at CNC Shield `Hold` pin |
| **GP26 (ADC0)** | Drain voltage sense (0-3.3 V) | Midpoint of 220k / 10k divider from MOSFET Drain |
| **GP27 (ADC1)** | HV rail sense (0-3.3 V) | Midpoint of 220k / 10k divider from Cap Bank / Workpiece (+) node |
| **GP25** | Onboard status LED | Solid ON = `hold`; fast blink (100 ms) = `nohv`; slow blink (500 ms) = `run` |
| **VSYS** | 5 V power input | CNC Shield V3 yellow 5 V pin |
| **GND** | Common ground | Star ground rail (shared with TC4420, MOSFET Source, DROK `-`, Uno GND) |

## Key Tuning Constants (`main.py`)

| Constant | Default | Meaning |
| --- | --- | --- |
| `PULSE_FREQ_HZ` | `20000` | 20 kHz pulse frequency (50 us period) |
| `DUTY_PCT` | `20` | 20% duty cycle (10 us ON, 40 us OFF) |
| `DIV` | `23.0` | Voltage divider ratio `(220k + 10k) / 10k = 23` |
| `SHORT_RATIO` | `0.15` | Average `V_drain / V_hv` below 0.15 indicates a wire-to-workpiece short |
| `SHORT_MS` | `20` | Short must persist 20 ms before asserting Feed Hold and cutting PWM |
| `CLEAR_RATIO` | `0.45` | Ratio must recover above 0.45 to release Hold |
| `HOLD_MIN_MS` | `300` | Minimum Feed Hold duration (ms) |
| `MIN_HV` | `15.0` | Below 15 V on HV sense, DROK PSU is treated as OFF (`nohv`) and PWM stays 0% |

## Flashing

1. Hold the Pico `BOOTSEL` button while plugging in USB and copy the latest official MicroPython `.uf2` for RP2040 onto the `RPI-RP2` drive.
2. Copy `main.py` to the root of the Pico filesystem using Thonny or `mpremote cp main.py :main.py`.
3. Open a 115200 baud serial monitor to observe 500 ms status telemetry (`run` / `hold` / `nohv`, HV voltage, Drain voltage, ratio).
