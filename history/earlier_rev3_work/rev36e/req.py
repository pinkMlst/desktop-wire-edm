import numpy as np
# required ellipse vertical semi-axis b so that boundary is >= w from slot points
# ellipse: (x/a)^2 + ((z-188)/b)^2 = 1, point inside if ...
def inside_dist_ok(px, pz, a, b, w):
    # check circle of radius w around point is inside ellipse: sample
    th = np.linspace(0, 2*np.pi, 72, endpoint=False)
    xs = px + w*np.cos(th); zs = pz + w*np.sin(th)
    xs = np.r_[xs, px]; zs = np.r_[zs, pz]
    return np.all((xs/a)**2 + ((zs-188)/b)**2 <= 1.0 + 1e-9)

def min_b(points, a, w=2.0, blo=5, bhi=80):
    for b in np.arange(blo, bhi, 0.05):
        if all(inside_dist_ok(px, pz, a, b, w) for px, pz in points):
            return b
    return None

# rear top slot roof and inner end, left side, as offsets from centre
pts_top = [(-(150-x), 220.9) for x in np.linspace(126.0, 137.2, 24)] + [(-(150-137.2), z) for z in np.linspace(215.1, 220.9, 8)]
pts_mid = [(-(150-x), 208.9) for x in np.linspace(126.0, 137.2, 24)] + [(-(150-137.2), z) for z in np.linspace(203.1, 208.9, 8)]
pts_low = [(-(150-x), 196.9) for x in np.linspace(126.0, 132.7, 16)] + [(-(150-132.7), z) for z in np.linspace(191.1, 196.9, 8)]
# also right low inner end 167.3
for a in (24.0, 22.0, 20.0):
    bt = min_b(pts_top, a)
    bm = min_b(pts_mid, a)
    bl = min_b(pts_low, a)
    print('a', a, 'b_top', bt, 'b_mid', bm, 'b_low', bl, 'crown', None if bt is None else 188+max(bt, bm or 0, bl or 0))

# nose slots: slot roof z 194.8, y extent; bore top 199
pts_nose_roof = [(x-150, 194.8) for x in np.linspace(138.05, 146.2, 16)]
pts_nose_bore = [(143-150, 199.0), (143-1.65-150, 199.0), (143+1.65-150, 199.0)]
for a in (12.0,):
    print('nose a', a, 'roof b', min_b(pts_nose_roof, a), 'bore b', min_b(pts_nose_bore, a))
    # without clearance circle, just containment + vertical
