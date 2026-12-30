import numpy as np

def curve_z(x, a, h, c):
    u = np.clip(np.abs(x)/a, 0, 1)
    return h + (c - h) * np.sqrt(np.maximum(1 - u*u, 0))

def clears(points, a, h, c, w):
    # distance from point to curve approx: sample curve densely and also vertical sides below h
    th = np.linspace(0, np.pi/2, 400)
    cx = a*np.cos(th); cz = h + (c-h)*np.sin(th)
    # vertical side from bottom to h at x=a
    sz = np.linspace(180, h, 80); sx = np.full_like(sz, a)
    bx = np.r_[cx, -cx, sx, -sx]; bz = np.r_[cz, cz, sz, sz]
    for px, pz in points:
        d = np.min(np.hypot(bx-px, bz-pz))
        # if point is outside the profile (above curve or outside side), fail
        if abs(px) > a + 1e-6:
            return False
        zc = curve_z(px, a, h, c) if abs(px) <= a else -1e9
        if pz > zc + 1e-6 and pz > h:
            return False
        if d < w - 1e-6:
            return False
    return True

def nose_points():
    pts = []
    # slot roof z=194.8, left slot x 138.05..146.2 -> offsets
    for x in np.linspace(138.05, 146.2, 20):
        pts.append((x-150, 194.8))
    # inner end x=146.2, z 192..194.8
    for z in np.linspace(192.0, 194.8, 6):
        pts.append((146.2-150, z))
    # bore top z=199, x 141.35..144.65
    for x in np.linspace(141.35, 144.65, 8):
        pts.append((x-150, 199.0))
    # mirror
    pts += [(-px, pz) for px, pz in pts]
    return pts

pts = nose_points()
# search h and c for a=12
best = None
for h in np.arange(188, 204, 0.25):
    for c in np.arange(max(h+0.5, 200), 216, 0.25):
        if clears(pts, 12.0, h, c, 2.0):
            # material removed proxy: area of profile above bottom ~ integral
            area = 2*a_int(12.0, h, c) if False else None
            score = (c, h)
            if best is None or c < best[0] - 1e-9 or (abs(c-best[0])<1e-9 and h < best[1]):
                best = (c, h)
            break
print('nose best (c,h)', best)

# rear points
def rear_points():
    pts=[]
    for x in np.linspace(126.0, 137.2, 24):
        pts.append((x-150, 220.9))
    for z in np.linspace(215.1, 220.9, 8):
        pts.append((137.2-150, z))
    for x in np.linspace(126.0, 137.2, 24):
        pts.append((x-150, 208.9))
    for z in np.linspace(203.1, 208.9, 6):
        pts.append((137.2-150, z))
    for x in np.linspace(126.0, 132.7, 14):
        pts.append((x-150, 196.9))
    pts += [(-px, pz) for px, pz in pts]
    return pts
rp = rear_points()
best=None
for h in np.arange(188, 226, 0.25):
    for c in np.arange(max(h+0.2, 210), 232, 0.25):
        if clears(rp, 24.0, h, c, 2.0):
            if best is None or c < best[0]-1e-9:
                best=(c,h)
            break
print('rear best (c,h)', best)

# middle no slots, a=20, nose ratio
print('middle ellipse crown', 188 + 20*17.15/12)
