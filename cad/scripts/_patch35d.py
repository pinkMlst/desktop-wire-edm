p="build_rev3.py"; s=open(p).read()
old="m -= cyl_z(M3, ARM_Z0 - 1, ARM_Z1 + 1, xx, yy)                  # take-up bracket screws from the top"
assert old in s, "nf"
s=s.replace(old,"m -= tear_z(M3, ARM_Z0 - 1, ARM_Z1 + 1, xx, yy, 0.0, -1.0)      # take-up bracket screws from the top; Rev 3.5 yrear print, teardrop toward -Y")
open(p,"w").write(s); print("ok")
