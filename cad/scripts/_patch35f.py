p="build_rev3.py"; s=open(p).read()
old="    for xx, yy in CRADLE_SCREWS:\n        m -= tear_z(M3T, PL_Z1 - 5, PL_Z1 + 1, xx, yy)                  # spool cradle screws (heat-set / self-tap), teardrop (X is print-up)\n"
assert s.count(old)==1, "08"
s=s.replace(old, old+"    for xx in (XC - 13.0, XC + 13.0):\n        m -= tear_z(DOWEL_D, PL_Z1 - 6.0 + 1.0, PL_Z1 + 0.1, xx, DOWEL_Y)   # Rev 3.5: 4.99 x 16 dowel, blind 5.0 deep (1.0 floor over the MGN12H)\n")
old2="    for xx, yy in CRADLE_SCREWS:\n        m -= cyl_z(M3, PL_Z1 - 1, PL_Z1 + 7, xx, yy)\n"
assert s.count(old2)==1, "08f"
s=s.replace(old2, old2+"""    # Rev 3.5: 4.99 x 16 mm steel dowels locating r3_08f on the r3_08 saddle plate, at (XC +-13, DOWEL_Y 303.5), beside the M3 screws.
    # Boss dia 9.5 on the front tab top (Z 173) up to Z 178; bore dia 5.12 through boss + tab (11.0) + 5.0 blind into the saddle = 16.0.
    for xx in (XC - 13.0, XC + 13.0):
        m += cyl_z(9.5, PL_Z1 + 5.9, PL_Z1 + 11.0, xx, DOWEL_Y)
        m -= cyl_z(DOWEL_D, PL_Z1 - 0.1, PL_Z1 + 11.1, xx, DOWEL_Y)
""")
s=s.replace("CRADLE_TIE_X = (XC - 8.5, XC + 8.5)","DOWEL_D = 5.12                                                      # Rev 3.5: printed bore for 4.99 mm dowel (snug hand press)\nDOWEL_Y = 303.5\nCRADLE_TIE_X = (XC - 8.5, XC + 8.5)",1)
open(p,"w").write(s); print("ok")
