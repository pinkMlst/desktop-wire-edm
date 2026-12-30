import json
B = "project files"
d = json.load(open(B + "build_summary.json")); a = json.load(open(B + "audit_rev3.json")); st = json.load(open(B + "stiffness.json")); oc = json.load(open(B + "orient_check.json")); cl = json.load(open(B + "clearances_new.json"))
rows = "\n".join("| %s | %d | %s | %s | %.1f | %.1f | %s | %s |" % (p["file"], p["qty"], " x ".join("%g" % e for e in p["extents"]), p["orient"], p["vol_cm3"], p["est_abs_g"], "yes" if p["watertight"] and p["bodies"] == 1 else "NO", "none" if not p["overhangs_gt8mm"] else "FLAGGED") for p in d)
n = sum(p["qty"] for p in d); g = sum(p["qty"] * p["est_abs_g"] for p in d)
tight = "\n".join("- %s: %.2f mm (at wire X %.0f, table Y %.0f)" % (t["pair"].replace("|", " vs "), t["gap"], t["xw"], t["yt"]) for t in a["tightest_clearances_mm"] if t["gap"] > 0.05)[:1800]
sa = st["lower arm portrait r3_09 (under-pass 102, with rail)"]; sb = st["lower arm landscape r3_09 (under-pass 76.5)"]
ua = st["upper arm portrait r3_08d (24 x 40, L 112)"]; ub = st["upper arm landscape r3_08d (20 x 24, L 86.5)"]
open(B + "MANIFEST.md", "w").write(f"""# Desktop Wire EDM Rev 3.1 manifest (portrait tank + benchtop electronics)

Moving-wire C-frame (X) on the rear beam, stationary 3-sided U-table (Y), dual-supported. The landscape Rev 3 is backed up in _prev_landscape/. Rev 2 files in ../rev2 are untouched.
Frame: X right, Y rear, Z up. All mm. Printed in ABS, support-free orientations (overhang check at 8 mm). STLs are held for the designer's approval; nothing has been sent to the print coordinator.

## Envelope
- Cut envelope: **149 (X) x 107.5 (Y) x 54 (Z) mm**. Wire X travel 74 to 223, table Y travel 45 to 152.5 (107.5 mm), cut height Z 41 (ledge top) to 95 (lower nozzle tip).
- Plate blank 170.6 x 107.5 x 20 (X range 64.7 to 235.3 on the ledges). Largest round stator that fits the depth: about 107 mm OD (a 108 mm OD stator can have its bore and slots cut, since they sit well inside the 107.5 mm reach, but not an OD skim pass).
- Y proof (portrait): the stem hugs the rear wall; the stem return wire is at Y 281.2 (rear lip 286.5 minus 5.3). The part rear edge stays 3.7 mm short of it (ribs start 2.2 before, plus 1.5 mm gap). The part front edge is 17.5 mm behind the table front bar (16 mm bar plus 1.5 mm), and the bar stays at Y >= 45 (front wall). With the wire at Y 170: D = ((281.2 - 3.7) - 17.5 - 45) / 2 = 107.5.
- X proof: the left limit (wire X 74) is the 08c nozzle holder vs the left riser (fails at 73.5, clears at 74). The right limit (wire X 223) is the black wire lead vs the right riser bridge (fails at 223.5, clears at 223). Side ledge inner edges (72.2 and 227.8) and strap clamps also clear the wire over the full range.

## Tank orientation and hose clip
- Tank is 200 (X) x 252.4 (Y) outside, centred X 150, Y 165.8. Base butt joint flipped: clear interior 300 along Y (48 mm margin around the tank), 260 along X (60 mm margin). All 300 mm bars and rails uncut.
- Tank and the print coordinator's rim rotated 90 degrees. Both directions were run over the full Y travel against the stem and both risers.
- **CCW chosen.** Hose clip at X 55.55 to 68.37, Y 253.2 to 267.8, Z 87.7 to 99.9. It is {oc["ccw"]["clip"]["x_gap_to_wire_range"]:.2f} mm outside the wire X range (74 to 223), so it never blocks the wire. Clearances over the full travel: stem (r3_09) 11.29 mm, left riser 16.7 mm, stem return wire 16.21 mm, blank 26.7 mm. The clip overlaps the blank footprint by 3.67 mm in plan only above Z 87.7 (blank top is Z 61), so it never touches a part.
- CW: the clip lands at X 231.6 to 244.5, Y 63.8 to 78.4 and hits the right riser r3_06 in 12 poses. Rejected.

## Benchtop electronics (Rev 3.1, all stationary)
- **DROK 0-60 V 8 A bench PSU**, 215 x 115 x 50 (metal cage), on its own feet on the bench behind the rear 2020 bar: X 52 to 267, Y 352 to 467, Z -5 to 45, directly under the Logic and Power boxes (box bottoms at Z 89 and 96). Front panel (display, V/I knobs, + post at X 232, - post at X 250) faces the rear (+Y). The 110/220 V switch is on the left side face (X 46 to 52, Y 395 to 421). Nearest structure: post_L and post_R 7.0 mm, bar_Rr and the rear corner plates 12.0 mm, bar_R 34.5 mm. The nearest moving part is 65.8 mm away over the nominal and 4 extreme poses.
- **Uno + CNC Shield V3 + 2 A4988** on the new printed tray r3_15 (86 x 70 x 4 mm plate, 4 bosses d7 x 7, M3 self-tap, 4 corner mounting holes d4.5, prints flat, no supports): tray X -45 to 41, Y 357 to 427, Z -5 to 6; the stack tops out at Z 32.2 (A4988 heatsinks). USB-B and DC jack face -X (left), the shield 12-36 V screw terminal is at the same end. Uno hole pattern 13.97/2.54, 15.24/50.8, 66.04/7.62, 66.04/35.56. Nearest structure: bar_Rr and the rear left corner plate 17.0 mm, post_L 20.3 mm, bar_L 37 mm. It sits behind the X motor and left of the PSU (gap 11 mm to the PSU); the nearest moving part is 74.5 mm away.
- Motors updated to the real ones: Y axis NEMA17 48 mm body (reaches Y -60), X axis NEMA17 34 mm body (reaches X -46).
- Cable routes (viewer layer Electronics and Wiring; source cables_rev3.py; cable length is constant, the bow height adapts to the pose):
  1. Gate + GND twisted pair, Logic Board right wall to Power Board left wall, 119 mm, U-drop in the 10 mm gap between the boxes.
  2. DROK + (red) and - (black), 182 mm each, from the front posts up and forward over the PSU top into the Power Board bottom.
  3. Twisted red + black 18 AWG spark trunk, 78 mm, Power Board right wall to a static split point at X 276, Y 300, Z 112 (right of post_R, under the beam).
  4. Red (+) branch to the right clamp screw head on the table: 320 mm incl. the bow, 398 mm Power Board to screw; bow follows the 107.5 mm Y travel (bow height 37 to 103 mm).
  5. Black (-) branch to the upper nozzle lead top (Z 176): 260 mm incl. the bow, 412 mm Power Board to the nozzle contact with the existing 74 mm nozzle riser; bow follows the 149 mm X travel (bow height 31 to 83 mm).
  Spark leads route at Z 112 to 122, above p06 (Z 118) by 2.6 mm and below the supply spool flange (Z 126) by 3.0 mm, never taut anywhere in the travel.
- Cut length: leads are about 40 and 41 cm routed, so cut them at about 45 cm each to leave room for ring terminals and strain relief.

## Audit (manifold boolean volumes, wire kerf vs blank excluded)
- Cables (swept envelope = strand radius + twist offset, 12-sided tubes vs every part, plus cable vs cable): 0 overlaps at nominal, 4 extremes and the 101-pose grid; no cable taut at any pose. Tightest cable gaps: spark_red to p06 2.6 mm, spark_black to the supply-spool yoke p08b 2.6 mm, spark_red to the supply spool 3.0 mm, spark_trunk to post_R 3.2 mm, spark_black to p08c 3.3 mm, spark_red to clamp 4.0 mm, to the tank rim 5.5 mm.
- Real overlaps: 0.000 mm3 at nominal, at all 4 X/Y extremes, and over a 10 x 10 pose grid (101 poses), for both the big-plate and small-part crossbar layouts.
- Wire plumbness: {a["plumb_max_tilt_deg"]:.3f} deg max tilt over {a["plumb_poses"]} poses; nozzle and bearing axis offset from the wire {a["plumb_max_axis_offset_mm"]:.3f} mm.
- Tightest non-mated clearances:
{tight}
- Files: audit_rev3.json, audit_plate_*.json, audit_small_*.json (scripts: audit_rev3.py, audit_final.py).

## Arm stiffness (hand calc, ABS E = 2200 MPa, per newton at the nozzle or bearing)
| | landscape | portrait |
|---|---|---|
| upper arm r3_08d section | 20 x 24, L 86.5 | 24 x 40, L 112 |
| upper arm vertical / lateral deflection (um per N) | {ub["defl_vertical_um_per_N"]} / {ub["defl_lateral_um_per_N"]} | {ua["defl_vertical_um_per_N"]} / {ua["defl_lateral_um_per_N"]} |
| lower arm r3_09 under-pass length | 76.5 | 102 (plus right rail X 7.5..10, Z 1.5..8) |
| lower arm bending alone (um per N, vertical) | {sb["arm_defl_um_per_N"]} | {sa["arm_defl_um_per_N"]} |
| lower arm incl. stem lean (um per N at bearing) | {sb["bearing_rise_incl_stem_um_per_N"]} (ribs 2.5 wide) | {sa["bearing_rise_incl_stem_um_per_N"]} (ribs now 5 wide) |
The 3.2 mm stem plate is the flexible link. The stem lean is limited at the rear by the acrylic wall (1.8 mm gap at the floor, 0.93 mm at the narrowest at the right limit). Keep wire tension low (a couple of newtons at most), or add an aluminium stiffener along the stem later.

## Printed parts ({n} pieces, about {g:.0f} g ABS total)
| file | qty | extents (mm) | print orientation | vol cm3 | est ABS g each | watertight, 1 body | overhangs > 8 mm |
|---|---|---|---|---|---|---|---|
{rows}

Print times and queue: the print coordinator has not been contacted. Hold for the designer's approval. r3_15 is the only new printed part in Rev 3.1; all other STLs are unchanged.

## Reused from Rev 2 (unchanged)
03_nema17_end_mount x2, 04_608zz_end_block x2 (X beam ends), 11 to 14 boxes, 01 corner plates x4. The 02 T-plates are not used. r3_04y is a trimmed 04 block for the rear Y end (it clears the through bar_L).

## Hardware
2x 300 mm MGN12H rails and blocks, 2x Tr8x2 300 mm screws and nuts, 2x 5-to-8 mm couplers, 2x NEMA17, 608-ZZ bearings with M8 bolts, 1x 608-2RS ceramic guide bearing, MK8 nozzles, 12 V 60 RPM worm motor, M3 hardware for clamps and T-nuts. 2020 bars all 300 mm, none cut.

## Deviations to know about
- Beam is carried by 2 printed posts (r3_01), not 300 mm 2020 columns.
- Side ledges are 7.5 mm (was 12) and the front bar 16 mm wide (was 21) so the wire can reach X 74 without cutting the ledge.
- The front bar cannot sit under the cut path, so the part sits behind it and rests on both side ledges.

## Other files
render_rev3.py and rev3_side_and_top_profile.png, export_viewer_scene.py, viewer_scene.json, build_page.py and rev3_page.tsx (interactive Page), scene_rev3.py, build_rev3.py, r3_lib.py, stiffness.py/json, orient_check.py/json.
""")
print(n, g)
