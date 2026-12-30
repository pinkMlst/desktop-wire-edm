import re
P="project files"
# ================= r3_lib =================
s=open(P+"r3_lib.py").read()
a=s.index("# ---- Rev 3.3d: spool axle yawed"); b=s.index("# Rev 3.3b: Logic and Power boxes are BUILT")
new='''# ---- Rev 3.3e: supply spool rides on the X carriage directly above the MGN12H (axle along X, centre X = XC, moves with the carriage) ----
SPOOL_YC, SPOOL_ZC = 336.0, 218.0   # axle: 6 mm behind the block centre (Y 330) so a 60 mm OD spool still clears the hanger plate (Y 300); axle high enough that a 60 mm flange clears the nut tower (Z 185)
SP_R_EMPTY, SP_R_FULL, SP_R_FULL_BIG = 12.0, 23.0, 28.0   # barrel radius, full radius (48 mm OD spool), full radius (60 mm OD spool)
SP_FL_D_BIG = 60.0
SPOOL = dict(xs=XC, y=SPOOL_YC, z=SPOOL_ZC, r_mid=17.5)
def wire_geom(r, Yc=SPOOL_YC, Zc=SPOOL_ZC):
    """planar (Y,Z) internal tangent between the spool layer circle (radius r, wire leaves the bottom) and F3 (wire wraps the upper-front, then drops vertically).
    returns beta (descent angle of the wire, rad), spool contact (Y,Z), F3 contact (Y,Z)"""
    beta = 0.1
    for _ in range(80):
        s, c = math.sin(beta), math.cos(beta)
        beta = math.atan2(Zc - F3_Z - (F_R + r) * c, Yc - F3_Y + (F_R + r) * s)
    s, c = math.sin(beta), math.cos(beta)
    return beta, (Yc + r * s, Zc - r * c), (F3_Y - F_R * s, F3_Z + F_R * c)
_FAN = {}
def wire_fan(gable=False, mx=1.2, mz=1.6, ulim=8.0 * 2, rset=(SP_R_EMPTY, SP_R_FULL_BIG)):
    """flared passage swept by the supply wire for every spool fill level (rset) and axial position (+-ulim), inflated by (mx, mz). gable=True adds a 45 deg roof on the +X side
    (so the hole prints without a flat bridge when X is the print-up axis)"""
    key = (gable, mx, mz, ulim, rset)
    if key in _FAN: return _FAN[key].copy() if hasattr(_FAN[key], "copy") else _FAN[key]
    pts = []; zs = []; zf = []
    for r in rset:
        b, Ps, Pf = wire_geom(r)
        zs.append(Ps[1]); zf.append(Pf[1])
        for u in (-ulim, ulim):
            for dx in (-mx, mx):
                for dz in (-mz, mz):
                    pts.append([XC + u + dx, Ps[0], Ps[1] + dz])
        for dx in (-mx, mx):
            for dz in (-mz, mz):
                pts.append([XC + dx, Pf[0], Pf[1] + dz])
    ys = {}
    if gable:
        hs = (max(zs) - min(zs) + 2 * mz) / 2.0; hf = (max(zf) - min(zf) + 2 * mz) / 2.0
        Ps0 = wire_geom(rset[0])[1][0]; Pf0 = wire_geom(rset[0])[2][0]
        pts.append([XC + ulim + mx + hs, Ps0, (max(zs) + min(zs)) / 2.0]); pts.append([XC + mx + hf, Pf0, (max(zf) + min(zf)) / 2.0])
    hull = trimesh.convex.convex_hull(np.array(pts))
    m = from_tm(hull)
    _FAN[key] = m
    return m
def tear_x(d, x0, x1, y, z, ay=0.0, az=1.0, seg=SEG):
    """horizontal hole along X, teardrop pointing along (ay, az) in the YZ plane (printed-up direction)"""
    return cyl_x(d, x0, x1, y, z, seg) + prism_yz(_tear_tri(d / 2.0, ay, az, y, z), x0, x1)
'''
s=s[:a]+new+s[b:]
# drop old stationary-spool constants
for pat in ["F1 = (284.0, 316.0)", "F2_DX, F2_Y = 5.0, 306.0", "Y_RUN = F1[1] - F_R", "SHELF = dict(x0=270.0, x1=298.0, y0=306.0, y1=445.0", "SHELF = dict(x0=268.0, x1=300.0, y0=306.0, y1=445.0"]:
    pass
open(P+"r3_lib.py","w").write(s)
