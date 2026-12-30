import sys, math, json
sys.path.insert(0, "project files")
import cables_rev3 as cb
from r3_lib import *
C = {c["n"]: c for c in cb.cables()}
def L(n, mx=False):
    ls = []
    for xw, yt in [(XC, YT_NOM), (XW_MIN, YT_MIN), (XW_MAX, YT_MAX), (XW_MIN, YT_MAX), (XW_MAX, YT_MIN)]:
        p, _ = cb.centerline(C[n], xw, yt); ls.append(cb.length(p))
    return max(ls)
def tw(n):
    c = C[n]
    if c["pitch"] <= 0 or c["off"] <= 0: return 1.0
    return math.sqrt(1 + (2 * math.pi * c["off"] / c["pitch"]) ** 2)
def cut(parts):
    # parts: list of cable names the single conductor runs through (each scaled by its own twist take-up)
    return sum(L(n) * tw(n) for n in parts)
rows = [
 ("DROK + terminal -> resistor lug (front)", ["drok_pos"]),
 ("Resistor lug (rear) -> Power Board HV-in pad", ["lead_hv", "psu_pair", "st_psu_hv"]),
 ("DROK - terminal -> Power Board GND pad", ["lead_drok_neg", "psu_pair", "st_psu_gnd"]),
 ("Logic gate (TC4420 OUT) -> Power gate pad", ["gate_gnd", "st_gate_l_g", "st_gate_g"]),
 ("Logic GND -> Power source/GND pad", ["gate_gnd", "st_gate_l_s", "st_gate_s"]),
 ("Power sense + -> Logic divider +", ["sense_pair", "st_sense_a", "st_sense_l_a"]),
 ("Power sense - -> Logic divider -", ["sense_pair", "st_sense_b", "st_sense_l_b"]),
 ("Power spark + (red) -> workpiece clamp", ["spark_trunk", "st_spark_red", "spark_red"]),
 ("Power spark - (black) -> upper wire guide", ["spark_trunk", "st_spark_blk", "spark_black"]),
 ("12 V supply + -> Wago +12 V (supply port)", ["v12_supply", "w_supply_p"]),
 ("12 V supply GND -> Wago GND (supply port)", ["v12_supply", "w_supply_g"]),
 ("Wago +12 V -> Logic Board 12 V+", ["v12_logic", "w_logic_p", "st_v12_p"]),
 ("Wago GND -> Logic Board GND", ["v12_logic", "w_logic_g", "st_v12_g"]),
 ("Wago +12 V -> CNC Shield V3 + terminal", ["v12_shield", "w_shield_p"]),
 ("Wago GND -> CNC Shield V3 - terminal", ["v12_shield", "w_shield_g"]),
 ("Wago +12 V -> pump +", ["v12_pump", "w_pump_p"]),
 ("Wago GND -> pump -", ["v12_pump", "w_pump_g"]),
 ("Wago +12 V -> worm motor +", ["v12_worm", "w_worm_p"]),
 ("Wago GND -> worm motor -", ["v12_worm", "w_worm_g"]),
 ("X stepper cable (Shield X header -> motor)", ["mot_x"]),
 ("Y stepper cable (Shield Y header -> motor)", ["mot_y"]),
]
out = []
for name, parts in rows:
    v = cut(parts); out.append(dict(name=name, mm=round(v), inch=round(v / 25.4, 2)))
    print("%-48s %4d mm  %6.2f in   %s" % (name, round(v), v / 25.4, "+".join(parts)))
json.dump(out, open("project files", "w"), indent=1)
