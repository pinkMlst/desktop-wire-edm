"""Build all 12 Rev 2 ABS-printable, support-free STLs for the designer's Desktop Wire EDM.
Every part is built in its natural engineering/assembly local frame first, then rotated
into its support-free print orientation (sitting flat at Z=0) before export.
"""
import os, math, json
import numpy as np
import trimesh
from manifold3d import Manifold, CrossSection

OUT = "project files"
os.makedirs(OUT, exist_ok=True)
SEG = 96
M3 = 3.4       # M3 clearance hole
M3_TAP = 2.6   # M3 self-tap pilot
M8 = 8.2       # M8 steel bolt clearance hole
MK8_TAP = 5.5  # M6 tap pilot for brass MK8 nozzle

def box(x0, x1, y0, y1, z0, z1):
    return Manifold.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])

def cyl_z(d, z0, z1, x, y, seg=SEG):
    return Manifold.cylinder(z1 - z0, d / 2, d / 2, seg).translate([x, y, z0])

def cyl_x(d, x0, x1, y, z, seg=SEG):
    return Manifold.cylinder(x1 - x0, d / 2, d / 2, seg).rotate([0, 90, 0]).translate([x0, y, z])

def cyl_y(d, y0, y1, x, z, seg=SEG):
    return Manifold.cylinder(y1 - y0, d / 2, d / 2, seg).rotate([-90, 0, 0]).translate([x, y0, z])

def prism_xz(pts, y0, y1):
    """Extrude 2D polygon [(x,z), ...] along Y from y0 to y1."""
    cs = CrossSection([pts])
    m = Manifold.extrude(cs, y1 - y0)  # (x, z, ext)
    m = m.rotate([90, 0, 0])           # (x, -ext, z)
    return m.translate([0, y1, 0])

def prism_yz(pts, x0, x1):
    """Extrude 2D polygon [(y,z), ...] along X from x0 to x1."""
    cs = CrossSection([pts])
    m = Manifold.extrude(cs, x1 - x0)  # (y, z, ext)
    # rotate so (y, z, ext) -> (ext, y, z):
    # Ry(90): (a,b,c)->(c,b,-a); better use explicit 3x4 affine matrix!
    # x' = ext (old z), y' = old x (y), z' = old y (z) -> det = +1!
    m = m.transform([[0, 0, 1, x0],
                     [1, 0, 0, 0],
                     [0, 1, 0, 0]])
    return m

def slot_z(length, width, z0, z1, x, y, along="x"):
    r = width / 2
    L = length - width
    if along == "x":
        return box(x - L/2, x + L/2, y - r, y + r, z0, z1) + cyl_z(width, z0, z1, x - L/2, y) + cyl_z(width, z0, z1, x + L/2, y)
    else:
        return box(x - r, x + r, y - L/2, y + L/2, z0, z1) + cyl_z(width, z0, z1, x, y - L/2) + cyl_z(width, z0, z1, x, y + L/2)

