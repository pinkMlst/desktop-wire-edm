import sys; sys.path.insert(0,"project files")
import build_rev3 as B, numpy as np
from r3_lib import *
from build_rev3 import _ccw

def sm(t):
    t=np.clip(t,0,1); return t*t*(3-2*t)

YS=np.linspace(189,292,12000)
def crown_curve(y1=196,y2=212,y3=230,smid=0.80):
    slope_t=28/42.5
    s=np.empty_like(YS)
    for i,yy in enumerate(YS):
        if yy<=y1: s[i]=smid*sm((yy-189)/(y1-189))
        elif yy<=y2: s[i]=smid
        elif yy<=y3: s[i]=smid*(1-sm((yy-y2)/(y3-y2)))
        else: s[i]=0
    z=205.15+np.concatenate([[0],np.cumsum((s[1:]+s[:-1])/2*np.diff(YS))])
    return z
CZ=crown_curve()
def crown(y):
    return float(np.interp(y, YS, CZ))

def half_w(y):
    if y<=205: return 12.0
    if y<=213: return 12.0+(y-205.0)
    if y<=284: return 20.0
    return 24.0

def b_of(y, yb=206.0, b_end=5.0):
    if y<=189: return 17.15
    if y>=yb: return b_end
    return 17.15+(b_end-17.15)*sm((y-189)/(yb-189))

def section(y, n=96):
    a=half_w(y)
    c=crown(y)
    b=b_of(y)
    zc=c-b
    zb=170.0
    xs=np.linspace(-a, a, n)
    zs=zc + b*np.sqrt(np.clip(1-(xs/a)**2,0,1))
    pts=[]
    # left bottom
    if zc > zb:
        pts.append((XC-a, zb))
        pts.append((XC-a, zc))
    else:
        # ellipse crosses zb
        # ((x)/a)^2 + ((z-zc)/b)^2 = 1
        val=1-((zb-zc)/b)**2
        xh=a*np.sqrt(max(val,0))
        pts.append((XC-xh, zb))
    for x,z in zip(xs, zs):
        if z >= zb-1e-6:
            pts.append((XC+x, z))
    if zc > zb:
        pts.append((XC+a, zc))
        pts.append((XC+a, zb))
    else:
        val=1-((zb-zc)/b)**2
        xh=a*np.sqrt(max(val,0))
        pts.append((XC+xh, zb))
    # dedupe
    out=[]
    for p in pts:
        if not out or abs(p[0]-out[-1][0])>1e-6 or abs(p[1]-out[-1][1])>1e-6:
            out.append(p)
    return out

def place(poly, y, t=0.02):
    # polygon (x,z) -> extrude along Z, rotate to put extrusion along Y
    cs=CrossSection([_ccw(poly)])
    m=Manifold.extrude(cs, t)
    # currently (x, z, extrude). rotate about X by -90: (x,y,z)->(x, z, -y)
    m=m.rotate([-90,0,0])
    # after -90 about X: (x,y,z) -> (x, z, -y). original y is z_coord, original z is extrude.
    # Let's just check bbox outside
    return m.translate([0, y, 0])

if __name__=='__main__':
    p=section(189)
    m=place(p, 189)
    print('bbox', np.round(m.bounding_box(),2))
    print('section pts', np.round(p,2).tolist()[:6], '...', np.round(p,2).tolist()[-3:])
