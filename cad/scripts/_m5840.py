import sys; sys.path.insert(0,"project files")
from r3_lib import *
# 5840-31ZY model. Shaft axis along X. Gearbox mounting face (mounting-boss side) toward +X at x = xf.
# u = horizontal in face, positive toward the NON-motor end (left end in drawing), v = vertical.
YS = TK_Y; ZS = TK_Z
def motor5840(xf, sgn_u=1.0, ys=None, zs=None):
    ys = YS if ys is None else ys; zs = ZS if zs is None else zs
    # gearbox body: flat faces 26.7 apart; +X face at xf-2 (mounting bosses 2 mm), -X face at xf-2-26.7
    g1 = xf - 2.0; g0 = g1 - 26.7
    u0 = -38.0; u1 = 20.0   # motor end .. far end, relative to shaft
    def yb(u): return ys + sgn_u * u
    ya, ybb = sorted((yb(u0), yb(u1)))
    gb = box(g0, g1, ya, ybb, zs - 19.75, zs + 19.75)
    # mounting bosses 2 mm on both faces (approx as pads around holes) skip: use full face raise? use plates
    # bearing bosses 4.5 mm, dia ~ 16
    gb += cyl_x(16.0, g1, g1 + 4.5, ys, zs) + cyl_x(16.0, g0 - 4.5, g0, ys, zs)
    # motor cylinder 31 OD x 57 from motor end
    ym0, ym1 = sorted((yb(u0), yb(u0 - 57.0)))
    mot = cyl_y(31.0, ym0, ym1, (g0 + g1) / 2.0, zs)
    # shafts: 15 mm beyond bearing boss outer faces
    sh_p = cyl_x(8.0, g1 + 4.5, g1 + 4.5 + 15.0, ys, zs)
    sh_m = cyl_x(8.0, g0 - 4.5 - 15.0, g0 - 4.5, ys, zs)
    return dict(gear=gb, motor=mot, shaft_p=sh_p, shaft_m=sh_m)
