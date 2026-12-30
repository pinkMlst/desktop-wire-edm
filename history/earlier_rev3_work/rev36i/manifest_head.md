## Rev 3.6i (Dec 25 2026): r3_08d nose blend and r3_08c rounded nose, pulley arc, underside fillet
Archived before this change in `_archive/` (suffix `_rev36h_pre_rev36i`): `r3_08d_upper_arm_x1.stl`, `r3_08c_upper_nozzle_holder_x1.stl`, `build_rev3.py`, `MANIFEST.md`, and `wire_edm_rev35_x_gantry_viewer.html`.

### Change
- `r3_08d`: the straight top ramp now leaves the nose crown at Y 192.5 with zero slope and joins the straight ramp at Y 220.5 with matching slope, so the convex kink at the nose seam is gone. The 3-sided rounded nose and the Rev 3.6h straight plan taper are unchanged.
- `r3_08c`: the front upper body is clipped in plan to the R 12.0 mm nose semicircle mirrored across the tip Y 180.5, so the square corners at X 138 and X 162 no longer poke past the blue nose. A short neck below Z 166 keeps the part one body through the tip, clear of the F3 pulley.
- `r3_08c`: the sharp top step above the pulley ear is replaced by one convex curve from Z 188 into the ear crown, tangent at both ends.
- `r3_08c`: the sharp notch under the pulley ear is replaced by a concave R 2.5 mm fillet tangent to the underside slope and the cheek rear face. The small rectangular gap at Y 179.9..180.0, Z 166.3..166.5 is closed.
- The 4 top bolt holes stay open.

### Result
- `r3_08d_upper_arm_x1.stl`: engineering bounds X 126.0..174.0, Y 180.5..292.0, Z 188.0..228.0. Volume 69.849 cm3. MD5 `c11a9c853e86e367d83909058e1cacd1`. Prints `yrear`, watertight, single body, `check_overhangs == []`. Print extents 48.0 x 40.0 x 111.5.
- `r3_08c_upper_nozzle_holder_x1.stl`: engineering bounds X 138.0..162.0, Y 164.0..207.5, Z 97.5..188.0. Volume 19.727 cm3, down from 26.567 cm3 in Rev 3.6h. MD5 `61a8beb6fe313f0e7cd2d6854adace03`. Prints `xface`, watertight, single body, `check_overhangs == []`. Print extents 43.5 x 90.5 x 24.0.
- Clearances: F3 pulley to r3_08c 0.050 mm, F3 bolt 0.200 mm, supply wire 1.171 mm, cut wire 2.600 mm. Take-up motor to r3_08d 2.219 mm. Wire fan to r3_08d 2.111 mm. All overlaps 0.
- Collisions involving r3_08c or r3_08d: 0 on plate (195 items) and small (192 items).
- Rear flange captive-nut region of r3_08d is unchanged from Rev 3.6h (960 sample points identical).
- Preview: `_rev36i/rev36i_r3_08d_08c.png`.
- Viewers: offline HTML, X-Gantry page, and master assembly page updated with p08c and p08d. Master `META.wires = []`.

