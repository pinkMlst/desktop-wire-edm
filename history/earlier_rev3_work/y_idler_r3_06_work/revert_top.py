
p = "project files"
s = open(p).read()
s = s.replace("BR_TOP_06 = 120.0     # : top bridge thickened 12 -> 14 mm upward (Z 106..120)",
              "BR_TOP_06 = 118.0     # : top bridge kept at Z 118 (12 mm); raising it to 120 deepened the pre-existing r3_10 / r3_08c overlap at the extreme rear + left corner")
s = s.replace("    - top bridge Z 106..120; M8 bores dia 8.35", "    - top bridge Z 106..118 (unchanged); M8 bores dia 8.35")
open(p, "w").write(s)
print(s.count("BR_TOP_06 = 118.0"))
