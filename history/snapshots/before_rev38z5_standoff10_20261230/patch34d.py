D="project files"
p=D+"elec_rev32.py"; s=open(p).read()
a=s.index('    sc_ = None; tn = None\n    for (ex, ey) in ((-20.0, -10.75), (20.0, 10.75)):')
b=s.index('    it["s12"]')
new='''    # Rev 3.4: resistor square at rear-left, held by the r3_16 clip; one M3 x 8 into the bar_Rr top T-slot at X 45
    px, py = 45.0, 330.0
    sc_ = cyl_z(3.0, 14.0, 35.0, px, py, 16) + cyl_z(5.5, 35.0, 37.3, px, py, 20)
    tn = box(px - 5.0, px + 5.0, py - 3.0, py + 3.0, 14.0, 16.4) - cyl_z(3.0, 13.0, 17.0, px, py, 16)
    it["res_screws"] = (sc_, "#868e96", "M3 x 8 screw of the r3_16 resistor clip into the bar_Rr top T-slot")
    it["res_tnuts"] = (tn, "#adb5bd", "M3 sliding T-nut of the r3_16 resistor clip")
'''
s=s[:a]+new+s[b:]
s=s.replace('"RX24 50 W 10 ohm aluminium-case resistor (gold), slanted 28.3 deg on the bar_Rr 2020"','"RX24 50 W 10 ohm aluminium-case resistor (gold), square at the rear-left corner of bar_Rr, held by r3_16 clip"')
open(p,"w").write(s)

p=D+"build_rev3.py"; s=open(p).read()
clip='''
# ================= 16 resistor hold-down clip (Rev 3.4) =================
def build_16():
    """Rev 3.4 ABS hold-down clip for the square RX24 on the rear-left corner of bar_Rr.
    Strap over the resistor top (Z 35..38), bolted at X 45 into the bar_Rr top T-slot; rear leg hooks into the rear side slot,
    front leg (X 21..26, past the end of bar_L) hooks into the front side slot. Prints strap-top down? -> flat, top face on bed."""
    m = box(-27.0, 40.0, 323.5, 336.5, 35.0, 38.0)
    m += box(38.0, 52.0, 323.5, 336.5, 20.0, 38.0)
    m -= box(38.0, 40.0, 323.0, 337.0, 20.0, 27.0)
    m -= cyl_z(3.4, 19.0, 39.0, 45.0, 330.0)
    m -= cyl_z(6.2, 35.0, 39.0, 45.0, 330.0)
    m += box(5.0, 12.0, 340.2, 343.7, 8.0, 38.0)
    m += box(5.0, 12.0, 338.4, 340.2, 8.0, 11.5)
    m += box(5.0, 12.0, 330.0, 343.7, 35.0, 38.0)
    m += box(21.0, 26.0, 316.3, 319.8, 8.0, 38.0)
    m += box(21.0, 26.0, 319.8, 321.6, 8.0, 11.5)
    m += box(21.0, 26.0, 316.3, 330.0, 35.0, 38.0)
    return m
'''
s=s.replace("\nPARTS = [", clip+"\nPARTS = [",1)
s=s.replace('("r3_15b_uno_enclosure_lid_x1.stl",             R33.build_15b, "upside", 1),','("r3_15b_uno_enclosure_lid_x1.stl",             R33.build_15b, "upside", 1),\n    ("r3_16_resistor_clip_x1.stl",                  build_16, "upside", 1),')
open(p,"w").write(s)
