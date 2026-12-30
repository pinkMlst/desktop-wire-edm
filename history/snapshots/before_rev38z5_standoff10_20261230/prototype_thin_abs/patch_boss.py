p='build_prototype_thin_abs.py'
s=open(p).read()
s=s.replace("m -= cyl_y(E.BUS_BOSS_D + 0.2, E.BUS_BOSS_FACE - 0.5, RIM - 0.001, E.BUS_X, z, 64)",
            "m -= cyl_y(E.BUS_BOSS_D + 0.2, E.BUS_BOSS_FACE - 0.5, RIM, E.BUS_X, z, 64)   # flush with the lid inner face, no skin left")
open(p,'w').write(s)
