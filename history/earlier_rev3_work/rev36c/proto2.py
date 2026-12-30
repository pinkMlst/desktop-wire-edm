import sys; sys.path.insert(0,'project files'); sys.path.insert(0,'project files')
import proto as P
import numpy as np

def sm(t):
    t=np.clip(t,0,1); return t*t*(3-2*t)

def n_of(y):
    # 2 at Y 189, rise to 6.5 by 191.2, then continue to 10 by 206
    if y<=189: return 2.0
    if y<191.3:
        return 2.0 + (6.5-2.0)*sm((y-189)/(191.3-189))
    if y<208:
        return 6.5 + (10.0-6.5)*sm((y-191.3)/(208-191.3))
    return 10.0

def w_arch(y):
    # 0 until 200, 1 by 216
    if y<=200: return 0.0
    if y>=216: return 1.0
    return float(sm((y-200)/(216-200)))

def z_super(x, a, crown, n):
    b=crown-188.0
    u=np.minimum(np.abs(x)/a, 1.0)
    return 188.0 + b*np.maximum(1-u**n, 0)**(1.0/n)

def z_arch(x, a, crown, b=5.0):
    zc=crown-b
    u=np.minimum(np.abs(x)/a, 1.0)
    return zc + b*np.sqrt(np.maximum(1-u**2, 0))

def profile_z(x, y):
    a=P.half_w(y)
    crown=P.crown(y)
    zs=z_super(x, a, crown, n_of(y))
    za=z_arch(x, a, crown, 5.0)
    w=w_arch(y)
    return (1-w)*zs + w*za

def section(y, npts=120):
    a=P.half_w(y)
    xs=np.linspace(-a, a, npts)
    zs=profile_z(xs, y)
    zb=170.0
    pts=[(P.XC-a, zb)]
    for x,z in zip(xs, zs):
        pts.append((P.XC+x, float(z)))
    pts.append((P.XC+a, zb))
    out=[]
    for p in pts:
        if not out or abs(p[0]-out[-1][0])>1e-7 or abs(p[1]-out[-1][1])>1e-7:
            out.append(p)
    return out
