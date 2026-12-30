import numpy as np

def profile_samples(a, h, c):
    th = np.linspace(0, np.pi/2, 600)
    cx = a*np.cos(th); cz = h + (c-h)*np.sin(th)
    sz = np.linspace(186, h, 120); sx = np.full_like(sz, a)
    return np.r_[cx, -cx, sx, -sx], np.r_[cz, cz, sz, sz]

def min_clear(points, a, h, c):
    bx, bz = profile_samples(a, h, c)
    worst = 1e9; wp=None
    for px, pz in points:
        d = np.min(np.hypot(bx-px, bz-pz))
        zc = h + (c-h)*np.sqrt(max(1-(abs(px)/a)**2, 0)) if abs(px) <= a else 0
        outside = (abs(px) > a + 1e-6) or (pz > max(zc, h) + 1e-4 and pz > zc + 1e-4)
        if outside:
            d = -d
        if d < worst:
            worst = d; wp = (round(px,2), round(pz,2), outside)
    return worst, wp

def nose_points(mouth_skip=1.0):
    pts=[]
    for x in np.linspace(138.05+mouth_skip, 146.2, 20):
        pts.append((x-150, 194.8))
    for z in np.linspace(192.0, 194.8, 6):
        pts.append((146.2-150, z))
    for x in np.linspace(141.35, 144.65, 8):
        pts.append((x-150, 199.0))
    pts += [(-px,pz) for px,pz in pts]
    return pts

pts = nose_points(1.0)
print('nose ellipse check', min_clear(pts, 12, 188, 205.15))
for h in [188, 192, 194.8, 196, 198, 200]:
    for c in [205.15, 206, 208, 210, 212]:
        w, wp = min_clear(pts, 12, h, c)
        if w >= 2.0:
            print('ok nose', 'h', h, 'c', c, 'clear', round(w,2))
            break
    else:
        print('no c for h', h, 'best at c212', min_clear(pts, 12, h, 212))

def rear_points(mouth_skip=0.3):
    pts=[]
    for x in np.linspace(126.0+mouth_skip, 137.2, 24):
        pts.append((x-150, 220.9))
    for z in np.linspace(215.1, 220.9, 8):
        pts.append((137.2-150, z))
    for x in np.linspace(126.0+mouth_skip, 137.2, 20):
        pts.append((x-150, 208.9))
    for x in np.linspace(126.0+mouth_skip, 132.7, 12):
        pts.append((x-150, 196.9))
    pts += [(-px,pz) for px,pz in pts]
    return pts
rp = rear_points()
print('rear current-like', min_clear(rp, 24, 222.9, 227.95))
for h in np.arange(210, 226, 1):
    found=False
    for c in np.arange(h, 230, 0.5):
        w, wp = min_clear(rp, 24, h, c)
        if w >= 2.0:
            print('ok rear h', h, 'c', c, 'clear', round(w,2), wp)
            found=True
            break
    if not found:
        print('no rear h', h, min_clear(rp, 24, h, 229.5))
