"""Hand-calc stiffness of the deepened arms (ABS E = 2200 MPa, printed Z-direction knock-down ignored) vs the landscape Rev 3 arms."""
import json
E = 2200.0
def comp(rects, axis):
    """rects: (x0,x1,z0,z1) in section plane (u = horizontal, v = vertical). returns I about the centroid for bending that curves in the v direction (axis='v') or u (axis='u')"""
    A = sum((r[1]-r[0])*(r[3]-r[2]) for r in rects)
    if axis == 'v':
        c = sum((r[1]-r[0])*(r[3]-r[2])*(r[2]+r[3])/2 for r in rects)/A
        return sum((r[1]-r[0])*(r[3]-r[2])**3/12 + (r[1]-r[0])*(r[3]-r[2])*((r[2]+r[3])/2-c)**2 for r in rects)
    c = sum((r[1]-r[0])*(r[3]-r[2])*(r[0]+r[1])/2 for r in rects)/A
    return sum((r[3]-r[2])*(r[1]-r[0])**3/12 + (r[1]-r[0])*(r[3]-r[2])*((r[0]+r[1])/2-c)**2 for r in rects)
out = {}
# upper arm: width b (X), height h (Z), cantilever from the hanger front to the nozzle-holder load
for tag, b, h, L in (("landscape r3_08d (20 x 24, L 86.5)", 20, 24, 86.5), ("portrait r3_08d (24 x 40, L 112)", 24, 40, 112.0)):
    Iv = b*h**3/12; Ix = h*b**3/12
    out["upper arm " + tag] = dict(I_vertical_mm4=round(Iv), I_lateral_mm4=round(Ix), defl_vertical_um_per_N=round(1e3*L**3/(3*E*Iv), 1), defl_lateral_um_per_N=round(1e3*L**3/(3*E*Ix), 1))
# lower under-pass arm (section normal to Y): left plate X-10..-5.3 Z1.5..27.5, floor rib X-10..10 Z1.5..4, (portrait) right rail X7.5..10 Z1.5..8
old = [(-10,-5.3,1.5,27.5), (-10,10,1.5,4.0)]
new = old + [(7.5,10,1.5,8.0)]
# stem (section normal to Z): plate X+-10 x Y3.2, ribs 2.5 x 4 at the two edges (Z 28..104 both, 20..28 left only)
def stem_I(ribs):
    rects = [(-10,10,0,3.2)] + [(-10,-7.5,-4,0)]*(1 if ribs>=1 else 0) + [(7.5,10,-4,0)]*(1 if ribs>=2 else 0)
    return comp([(0,3.2,-10,10)] + ([(-4,0,-10,-7.5)] if ribs>=1 else []) + ([(-4,0,7.5,10)] if ribs>=2 else []), 'u')
# note: stem bends about X axis with the Y direction as the deep direction -> I = sum over rects of w_x * d_y^3/12 + A d^2
def stem_Ix(ribs):
    rs = [(-10,10,0,3.2)] + ([(-10,-5,-4,0)] if ribs>=1 else []) + ([(5,10,-4,0)] if ribs>=2 else [])
    return comp(rs, 'v')
I_s0, I_s1, I_s2 = stem_Ix(0), stem_Ix(1), stem_Ix(2)
for tag, sec, L in (("landscape r3_09 (under-pass 76.5)", old, 76.5), ("portrait r3_09 (under-pass 102, with rail)", new, 102.0)):
    Iv = comp(sec, 'v'); Ih = comp(sec, 'u')
    d_arm = 1e3 * L**3 / (3*E*Iv)
    # stem rotation per N of vertical load at the bearing: M = L per N, Z 1.5..20 plate only, 20..28 left rib, 28..104 both ribs
    th = L * ((104-27.5)/(E*I_s2))      # the knee (Z<27.5) is stiffened by the full-length side plate, so only the stem above it flexes
    out["lower arm " + tag] = dict(I_vertical_mm4=round(Iv), I_lateral_mm4=round(Ih), stem_I_mm4=[round(I_s0), round(I_s1), round(I_s2)],
        arm_defl_um_per_N=round(d_arm, 1), stem_rotation_mrad_per_N=round(th*1e3, 2), bearing_rise_incl_stem_um_per_N=round(d_arm + th*L*1e3, 1),
        lateral_defl_um_per_N=round(1e3*L**3/(3*E*Ih), 1))
json.dump(out, open("project files", "w"), indent=1)
for k, v in out.items(): print(k, v)
