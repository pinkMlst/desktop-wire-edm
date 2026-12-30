import numpy as np
from scipy.optimize import brentq
k=28/42.5
def slope(y): return 200+k*(y-179.5)
for zc in (188.0,):
  for rz in (18, 20, 22, 24, 26):
    for ry in (8.5, 9.0, 9.5, 10.0):
      yc=179.5+ry
      # tangent condition residual: find t where slope of ellipse = k, compare z
      t=np.arctan(k*ry/rz)
      y=yc-ry*np.sin(t); z=zc+rz*np.cos(t)
      # intersection of ellipse with slope: scan
      ys=np.linspace(179.5, yc, 2000)
      ze=zc+rz*np.sqrt(np.clip(1-((ys-yc)/ry)**2,0,1))
      diff=ze-slope(ys)
      cross=np.where(np.diff(np.sign(diff)))[0]
      # top of ellipse vs slope at yc
      print(f"rz{rz} ry{ry}: tangent point y{y:.2f} z{z:.2f} slope there {slope(y):.2f} (diff {z-slope(y):+.2f}); crossings {len(cross)}; ellipse top {zc+rz:.1f} vs slope at yc {slope(yc):.2f}")
