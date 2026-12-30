# Wire EDM spark generator, Raspberry Pi Pico (MicroPython)  Rev 1, Dec 30 2026
# Pins (logic board):
#   GP10 -> TC4420 input -> IRFP250N gate (10k pull-down keeps it off at boot)
#   GP11 -> SR5200 diode (stripe at GP11) -> CNC shield Hold. LOW = feed hold.
#   GP26 / ADC0 <- Drain sense divider (220k/10k, 1/23)
#   GP27 / ADC1 <- +HV sense divider   (220k/10k, 1/23)
#   GP25 onboard LED: slow blink = running, solid = holding on short, fast blink = no HV
from machine import Pin, PWM, ADC
import time

# ---- tunable settings ----
PULSE_FREQ_HZ = 20000     # 50 us period
DUTY_PCT      = 20        # 10 us on, 40 us off
DIV           = 23.0      # divider ratio
SHORT_RATIO   = 0.15      # avg drain/HV below this = wire shorted to work
SHORT_MS      = 20        # must stay shorted this long before hold
CLEAR_RATIO   = 0.45      # must recover above this to release
HOLD_MIN_MS   = 300       # minimum hold time
MIN_HV        = 15.0      # below this the DROK is off: no pulses
SAMPLES       = 64
REPORT_MS     = 500
# --------------------------

gate = PWM(Pin(10)); gate.freq(PULSE_FREQ_HZ); gate.duty_u16(0)
hold = Pin(11, Pin.OUT, value=1)
adc_d = ADC(26); adc_hv = ADC(27)
led = Pin(25, Pin.OUT)
K = 3.3 / 65535 * DIV
duty = int(65535 * DUTY_PCT / 100)

def avg(adc):
    s = 0
    for _ in range(SAMPLES):
        s += adc.read_u16()
    return s / SAMPLES * K

state = "run"; t_short = None; t_hold = 0; t_rep = 0; t_led = 0
gate.duty_u16(duty)
print("EDM pico start", PULSE_FREQ_HZ, "Hz", DUTY_PCT, "%")
while True:
    now = time.ticks_ms()
    vhv = avg(adc_hv); vd = avg(adc_d)
    r = vd / vhv if vhv > 1 else 0
    if vhv < MIN_HV:
        gate.duty_u16(0); hold.value(1); state = "nohv"
    elif state == "nohv":
        gate.duty_u16(duty); state = "run"
    elif state == "run":
        if r < SHORT_RATIO:
            if t_short is None: t_short = now
            elif time.ticks_diff(now, t_short) > SHORT_MS:
                gate.duty_u16(0); hold.value(0); state = "hold"; t_hold = now
        else:
            t_short = None
    elif state == "hold":
        if time.ticks_diff(now, t_hold) > HOLD_MIN_MS and r > CLEAR_RATIO:
            hold.value(1); gate.duty_u16(duty); state = "run"; t_short = None
    # LED
    if state == "hold": led.value(1)
    elif time.ticks_diff(now, t_led) > (100 if state == "nohv" else 500):
        led.toggle(); t_led = now
    if time.ticks_diff(now, t_rep) > REPORT_MS:
        print("%s HV %.1f V  drain %.1f V  ratio %.2f" % (state, vhv, vd, r)); t_rep = now
