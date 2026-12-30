import numpy as np
k = 28.0/42.5
def slope(y): return 200 + k*(y-179.5)
for zc, rz in [(194,12),(194,14),(196,14),(196,16),(198,16),(192,12),(195,15),(197,15),(193,13)]:
    # tangency: point on ellipse zc+rz*cos t, y = yc - ry sin t ; slope dz/dy = k
    # ellipse param: y = yc - ry*sin(t), z = zc + rz*cos(t), t from 0 at top
    # dy/dt = -ry cos t, dz/dt = -rz sin t => dz/dy = (rz sin t)/(ry cos t) = (rz/ry) tan t
    # tangent to slope: (rz/ry) tan t = k
    # also point on slope.
    # solve for ry and yc: tip: yc - ry = 179.5 => yc = 179.5 + ry
    # At tangency t: y = yc - ry sin t = 179.5 + ry(1 - sin t)
    # z = zc + rz cos t = slope(y) = 200 + k*ry*(1-sin t)
    # and tan t = k*ry/rz
    # iterate ry
    from scipy.optimize import fsolve
    def f(ry):
        t = np.arctan(k*ry/rz)
        y = 179.5 + ry*(1-np.sin(t))
        z = zc + rz*np.cos(t)
        return z - slope(y)
    ry = float(fsolve(f, 10.0)[0])
    t = np.arctan(k*ry/rz)
    yt = 179.5 + ry*(1-np.sin(t)); zt = zc + rz*np.cos(t)
    # bottom intersection z=188
    # ((y-yc)/ry)^2 + ((188-zc)/rz)^2 = 1
    yc = 179.5+ry
    v = 1 - ((188-zc)/rz)**2
    yb = yc - ry*np.sqrt(v) if v>0 else np.nan
    # front-most z of ellipse is zc, y=179.5
    print(f"zc={zc} rz={rz} ry={ry:.2f} tangent at y={yt:.2f} z={zt:.2f} bottom front y={yb:.2f} top of ell={zc+rz}")
