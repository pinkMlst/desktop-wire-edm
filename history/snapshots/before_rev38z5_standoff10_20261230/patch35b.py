p="build_rev3.py"; s=open(p).read()
old="m -= cyl_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, xx, y)              # nozzle holder pilots (moved off the wire fan)"
assert old in s
s=s.replace(old,"m -= tear_z(M3T, ARM_Z0 - 1, ARM_Z0 + 8, xx, y, 0.0, -1.0)  # nozzle holder pilots; Rev 3.5 prints yrear (print-up -Y), teardrop toward -Y")
old2="    m -= box(124.0, 135.8, 250.2, 284.2, 187.0, 229.0)\n"
assert old2 in s
s=s.replace(old2, old2+"    # yrear print: 45 deg ramp where the left wall resumes at the front end of the notch (no flat start in air)\n    m -= prism_xy([(124.0, 250.3), (135.8, 250.3), (130.0, 244.5), (124.0, 244.5)], 187.0, 229.0)\n")
o3='("r3_08d_upper_arm_x1.stl",                      build_08d, "upside", 1)'
assert o3 in s
s=s.replace(o3,'("r3_08d_upper_arm_x1.stl",                      build_08d, "yrear", 1)')
open(p,"w").write(s); print("ok")
