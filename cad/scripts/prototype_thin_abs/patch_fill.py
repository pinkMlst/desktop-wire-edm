p='build_prototype_thin_abs.py'
s=open(p).read()
s=s.replace("m += cyl_y(E.BUS_CB_D + 0.2, RIM - 0.01, PY_LID, E.BUS_X, z, 48)",
            "m += cyl_y(E.BUS_CB_D + 0.2, RIM, PY_LID, E.BUS_X, z, 48)")
open(p,'w').write(s)
