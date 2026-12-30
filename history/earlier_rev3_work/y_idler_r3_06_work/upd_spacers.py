
import sys
sys.path.insert(0, "project files")
p = "project files"
s = open(p).read()
if "r3_06d" not in s:
    s = s.replace('''if __name__ == "__main__":''', '''# ---- : centered spacers r3_06d (4 identical) ----
# the designer (): centre the 608ZZ over the 2020 top T-slot (X 10.0) so its outer edges ride the slot bevels for lateral restraint
# now that the r3_06 clevis cheeks are trimmed to Z 21.5. 7.05 + 7.07 + 7.05 = 21.17 inside the 21.20 clevis gap (0.03 running clearance).
CTR = 7.05
CH_CTR = 0.35

if __name__ == "__main__":''')
    s = s.replace('''              "bounds", np.round(tm.bounds, 3).tolist(), "vol_cm3", round(tm.volume / 1000, 4), "overhang faces/area", overhangs(tm))
''', '''              "bounds", np.round(tm.bounds, 3).tolist(), "vol_cm3", round(tm.volume / 1000, 4), "overhang faces/area", overhangs(tm))
    tm = export(spacer(CTR, CH_CTR), "r3_06d_roller_spacer_centered_x4.stl")
    clr = GAP - BRG_W - 2 * CTR
    b0 = CLEV_L + (GAP - (2 * CTR + BRG_W)) / 2 + CTR; b1 = b0 + BRG_W
    print("centered: spacer", CTR, "x4, stack", round(2 * CTR + BRG_W, 3), "clearance", round(clr, 3),
          "bearing X", round(b0, 3), round(b1, 3), "centre", round((b0 + b1) / 2, 3))
    print("r3_06d_roller_spacer_centered_x4.stl", "wt", tm.is_watertight, "bodies", tm.body_count, "wind", tm.is_winding_consistent,
          "bounds", np.round(tm.bounds, 3).tolist(), "vol_cm3", round(tm.volume / 1000, 4), "overhang faces/area", overhangs(tm))
''')
    open(p, "w").write(s)
print("ok")
