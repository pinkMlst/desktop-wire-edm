import sys; sys.path.insert(0,"project files")
import numpy as np
import scene_rev3 as sc, elec_rev32 as E
from r3_lib import *
CX=1.0
def resistor():
    b,l=E.res_local()
    return (b+l).translate([CX,330.0,20.0])
def clip():
    # strap over the resistor top (Z 35..38), Y 323.5..336.5
    m = box(-27.0, 40.0, 323.5, 336.5, 35.0, 38.0)
    # right foot down to bar top at X 40..52
    m += box(38.0, 52.0, 323.5, 336.5, 20.0, 38.0)
    m -= box(38.0, 40.0, 323.0, 337.0, 20.0, 27.0)  # keep clear of right lug? lug X 26..37
    m -= cyl_z(3.4, 19.0, 39.0, 45.0, 330.0)
    m -= cyl_z(6.2, 35.0, 39.0, 45.0, 330.0)   # head recess
    # left legs down front and rear faces at X -4..2
    # rear leg + hook into rear side slot
    m += box(5.0, 12.0, 340.2, 343.7, 8.0, 38.0)
    m += box(5.0, 12.0, 338.4, 340.2, 8.0, 11.5)
    m += box(5.0, 12.0, 330.0, 343.7, 35.0, 38.0)
    # front leg beyond bar_L end (bar_L ends X 20), hook into front side slot
    m += box(21.0, 26.0, 316.3, 319.8, 8.0, 38.0)
    m += box(21.0, 26.0, 319.8, 321.6, 8.0, 11.5)
    m += box(21.0, 26.0, 316.3, 330.0, 35.0, 38.0)
    return m
