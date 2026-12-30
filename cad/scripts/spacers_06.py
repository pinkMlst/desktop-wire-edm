"""Rev 3.7k: uneven inner-race spacers for the two r3_06 roller bearings (608ZZ) on bar_L.
Does not import or modify build_rev3.py / scene_rev3.py (read-only measurement done separately).
Run: /workspace/rev3_venv/bin/python spacers_06.py
"""
import numpy as np, trimesh
from manifold3d import Manifold, CrossSection

OUT = "./"
# ---- measured from the scene (scene_rev3.build(), r3_06 on bar_L) ----
CLEV_L, CLEV_R = -0.6, 20.6      # r3_06 clevis inner faces (X)
GAP = CLEV_R - CLEV_L           # 21.2
BAR_X0, BAR_X1, BAR_TOP = 0.0, 20.0, 20.0
SLOT_X0, SLOT_X1 = 7.0, 13.0    # standard 2020 6 mm top T-slot mouth (bar is modelled as a plain box)
AX_Y, AX_Z = 138.75, 31.0       # roller 0 axle (roller 1 at Y 178.75)
BRG_W = 7.07                    # the measured 608ZZ width
BRG_OD, BRG_ID = 22.0, 8.0
IR_OD = 12.0                    # inner race OD (approx)
SH_ID = 12.6                    # shield inner edge (approx)
# ---- spacer design ----
ID, OD = 8.40, 11.60
THIN = 1.60                     # 1.60: sturdy 8-layer print, bearing sits X 1.00..8.07 (6.00 mm on outer land)
THICK = GAP - BRG_W - THIN      # 12.53
CH_THICK = 0.40
CH_THIN = 0.30                  # clean 45-deg edge break on 1.60 tall spacer
SEG = 128

def spacer(h, ch):
    ro, ri = OD / 2, ID / 2
    prof = [(ri, 0), (ro - ch, 0), (ro, ch), (ro, h - ch), (ro - ch, h), (ri, h)]
    cs = CrossSection([prof])
    return Manifold.revolve(cs, SEG)

def export(m, name):
    me = m.to_mesh()
    tm = trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=True)
    tm.apply_translation(-tm.bounds[0])
    tm.export(OUT + name)
    return tm

def overhangs(tm):
    nz = tm.face_normals[:, 2]; zc = tm.triangles_center[:, 2]
    steep = (nz < -0.715) & (zc > 0.15)
    return int(steep.sum()), float(tm.area_faces[steep].sum())

# ---- rev-update centered spacers r3_06d (4 identical) ----
# the builder: centre the 608ZZ over the 2020 top T-slot (X 10.0) so its outer edges ride the slot bevels for lateral restraint
# now that the r3_06 clevis cheeks are trimmed to Z 21.5. 7.05 + 7.07 + 7.05 = 21.17 inside the 21.20 clevis gap (0.03 running clearance).
CTR = 7.05
CH_CTR = 0.35

if __name__ == "__main__":
    print("gap", GAP, "thin", THIN, "thick", THICK, "sum", THIN + BRG_W + THICK)
    b0 = CLEV_L + THIN; b1 = b0 + BRG_W
    print("bearing X", b0, b1, "slot overlap", max(0, min(b1, SLOT_X1) - max(b0, SLOT_X0)),
          "land", (min(b1, SLOT_X0) - max(b0, BAR_X0)) + max(0, min(b1, BAR_X1) - max(b0, SLOT_X1)))
    for h, ch, n in ((THIN, CH_THIN, "r3_06b_roller_spacer_thin_x2.stl"), (THICK, CH_THICK, "r3_06c_roller_spacer_thick_x2.stl")):
        tm = export(spacer(h, ch), n)
        print(n, "wt", tm.is_watertight, "bodies", tm.body_count, "wind", tm.is_winding_consistent,
              "bounds", np.round(tm.bounds, 3).tolist(), "vol_cm3", round(tm.volume / 1000, 4), "overhang faces/area", overhangs(tm))
    tm = export(spacer(CTR, CH_CTR), "r3_06d_roller_spacer_centered_x4.stl")
    clr = GAP - BRG_W - 2 * CTR
    b0 = CLEV_L + (GAP - (2 * CTR + BRG_W)) / 2 + CTR; b1 = b0 + BRG_W
    print("centered: spacer", CTR, "x4, stack", round(2 * CTR + BRG_W, 3), "clearance", round(clr, 3),
          "bearing X", round(b0, 3), round(b1, 3), "centre", round((b0 + b1) / 2, 3))
    print("r3_06d_roller_spacer_centered_x4.stl", "wt", tm.is_watertight, "bodies", tm.body_count, "wind", tm.is_winding_consistent,
          "bounds", np.round(tm.bounds, 3).tolist(), "vol_cm3", round(tm.volume / 1000, 4), "overhang faces/area", overhangs(tm))
