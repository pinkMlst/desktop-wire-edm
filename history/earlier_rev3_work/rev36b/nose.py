import sys; sys.path.insert(0,"project files")
import numpy as np
from build_rev3 import *
from r3_lib import *

def ellipsoid(c, r, seg=160):
    return Manifold.sphere(1.0, seg).scale(list(r)).translate(list(c))

# r3_08d dome parameters
D_TIP_Y = 179.5
D_RY = 9.5          # Y semi-axis
D_ZC = 188.0        # ellipsoid equator at the bottom face
D_RZ = 12.0         # Z semi-axis: equator Z188 -> top of nose Z200
D_RX = 12.0         # X semi-axis = nose half width

def dome_08d(m):
    yc = D_TIP_Y + D_RY
    ell = ellipsoid((XC, yc, D_ZC), (D_RX, D_RY, D_RZ))
    # keep everything behind the ellipsoid centre plane, intersect the nose zone with the ellipsoid
    back = box(100.0, 200.0, yc, 320.0, 150.0, 260.0)
    return m ^ (ell + back)

# r3_08c lower boss: vertical elliptic cylinder (rounding in plan only), tip stays at Y 164
C_TIP_Y = 164.0
C_RY = 6.0
C_RX = 10.0
def nose_08c(m):
    yc = C_TIP_Y + C_RY
    cyl = Manifold.cylinder(20.0, 1.0, 1.0, 192).scale([C_RX, C_RY, 1.0]).translate([XC, yc, 90.0])
    back = box(100.0, 200.0, yc, 320.0, 90.0, 110.0)
    zone = box(100.0, 200.0, 150.0, 320.0, 95.0, 101.5)   # only the lower boss
    keep = cyl + back
    # outside zone unchanged
    return (m ^ zone ^ keep) + (m - zone)
