import json
d = json.load(open("project files"))
a = json.load(open("project files"))
rows = "\n".join("| %s | %d | %s | %s | %.1f | %.1f | %s | %s |" % (p["file"], p["qty"], " x ".join("%g" % e for e in p["extents"]), p["orient"], p["vol_cm3"], p["est_abs_g"], "yes" if p["watertight"] and p["bodies"] == 1 else "NO", "none" if not p["overhangs_gt8mm"] else "FLAGGED") for p in d)
n = sum(p["qty"] for p in d); g = sum(p["qty"] * p["est_abs_g"] for p in d)
tight = "\n".join("- %s: %.2f mm (at wire X %.0f, table Y %.0f)" % (t["pair"].replace("|", " vs "), t["gap"], t["xw"], t["yt"]) for t in a["tightest_clearances_mm"] if t["gap"] > 0.05)[:1800]
open("project files", "w").write(f"""# Desktop Wire EDM Rev 3 manifest

Moving-wire C-frame (X) on the rear beam, stationary 3-sided U-table (Y), dual-supported. Rev 2 files in ../rev2 are untouched.
Frame: X right, Y rear, Z up. All mm. Printed in ABS, support-free orientations (overhang check at 8 mm).

## Envelope
- Cut envelope: **170 (X) x 82 (Y) x 54 (Z) mm**. Wire X travel 70 to 240, table Y travel 56 to 138 (82 mm), cut height Z 41 (ledge top) to 95 (lower nozzle tip).
- Y proof: the submerged lower arm stem hugs the rear wall at Y 241.2 (no holes in the acrylic), ribs from Y 239, so the part rear edge is at most Y 237.5. The table front bar (16 mm) plus 1.5 mm kerf clearance must clear the front wall, so the bar stays at Y >= 56. Wire Y = 155.5 = 56 + 17.5 + D and 155.5 + D <= 237.5 give D = 82.
- X: the wire moves, so X is 1x. The rim clip at X 252 to 267 (the print coordinator's tank clip) stops the stem past X 240. Moving that clip would free about 20 mm more.

## Audit (manifold boolean volumes, wire kerf vs blank excluded)
- Real overlaps: 0.000 mm3 at nominal, at all 4 X/Y extremes, and over a 10 x 10 pose grid (plate blank), plus the small-part crossbar variant (extremes, 10 x 10 grid).
- Wire plumbness: {a["plumb_max_tilt_deg"]:.3f} deg max tilt over {a["plumb_poses"]} poses; nozzle and bearing axis offset from the wire {a["plumb_max_axis_offset_mm"]:.3f} mm.
- Tightest non-mated clearances at extremes:
{tight}
- Files: audit_rev3.json, audit_plate_*.json, audit_small_*.json (scripts: audit_rev3.py, audit_final.py).

## Printed parts ({n} pieces, about {g:.0f} g ABS total)
| file | qty | extents (mm) | print orientation | vol cm3 | est ABS g each | watertight, 1 body | overhangs > 8 mm |
|---|---|---|---|---|---|---|---|
{rows}

Print times and queue: hand these STLs to the print coordinator; not estimated here.

## Reused from Rev 2 (unchanged)
03_nema17_end_mount x2, 04_608zz_end_block x2, 11 to 14 boxes (power and logic on the rear structure, no ears), 01 corner plates x4. The 02 T-plates are not used.

## Hardware
8x 300 mm 2020 bars (5 used in the frame, uncut), 2x 300 mm MGN12H rails and blocks, 2x Tr8x2 300 mm screws and nuts, 2x 5-to-8 mm couplers, 2x NEMA17, 608-ZZ bearings with M8 bolts (right-side roller pair plus end blocks), 1x 608-2RS ceramic guide bearing, MK8 nozzles (lower power-feed nozzle exposes M6 thread for washer, ring terminal and nut), 12 V 60 RPM worm motor, M3 hardware for clamps and T-nuts.

## Deviations to know about
- Beam is carried by 2 printed posts (r3_01), not 300 mm 2020 columns.
- The right 608-ZZ roller leg function moved into the table yoke r3_06.
- The front bar cannot sit under the cut path, so the part sits behind it and rests on both side ledges (7 mm each). Small parts use the crossbar r3_07c and an overhanging cut region.
- Right-side X travel needs the rim clip relocated to go beyond X 240.

## Other files
render_rev3.py and rev3_side_and_top_profile.png (side section and top plan with dimensions), export_viewer_scene.py, viewer_scene.json, build_page.py and rev3_page.tsx (interactive Page), scene_rev3.py, build_rev3.py, r3_lib.py.
""")
print(n, g)
