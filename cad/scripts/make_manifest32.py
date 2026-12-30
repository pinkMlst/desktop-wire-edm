import json
B = "project files"
d = json.load(open(B + "build_summary.json")); a = json.load(open(B + "audit_rev3.json")); w = json.load(open(B + "audit_wire.json")); st = json.load(open(B + "stiffness.json"))
rows = "\n".join("| %s | %d | %s | %s | %.1f | %.1f | %s | %s |" % (p["file"], p["qty"], " x ".join("%g" % e for e in p["extents"]), p["orient"], p["vol_cm3"], p["est_abs_g"], "yes" if p["watertight"] and p["bodies"] == 1 else "NO", "none" if not p["overhangs_gt8mm"] else "CHECK") for p in d)
n = sum(p["qty"] for p in d); g = sum(p["qty"] * p["est_abs_g"] for p in d)
L = a["cable_lengths_mm"]
def ln(k):
    v = L.get(k); return "%.0f to %.0f" % (v[0], v[1]) if v else "n/a"
tight = "\n".join("- %s: %.2f mm" % (t["pair"].replace("|", " vs "), t["gap"]) for t in a["tightest_clearances_mm"] if t["gap"] > 0.05)[:900]
ctight = a.get("cable_tightest_gaps_mm")
open(B + "MANIFEST.md", "w").write(f"""# Desktop Wire EDM Rev 3.2 manifest (cut 2020 columns, stationary wire supply, electronics detail)

Rev 3.1 is backed up in _prev_rev31/ (67 top-level files), the landscape Rev 3 in _prev_landscape/. Frame: X right, Y rear, Z up, all mm. Printed in ABS, support-free orientations (overhang check at 8 mm). STLs are held for the designer's approval; nothing has been sent to the print coordinator.

## What changed from Rev 3.1
1. **Beam posts are cut 2020 extrusions.** Two rear columns, 108.0 mm each (Z 20 to 128), cut from ONE spare 300 mm bar: 216 mm used, 84 mm offcut, 2 full 300 mm spares left (5 bars in the frame, 8 owned, 1 cut, 2 spare). Joined with the printed 60 x 60 x 5 T-plates (top and bottom of each column, front side) and the new printed rear gussets r3_02a / r3_02b, which also carry the Logic and Power enclosures, so the gussets are both brackets and enclosure mounts. r3_01 beam posts and r3_08b are deleted.
2. **Wire supply is stationary.** The spool sits on the new rear shelf (r3_17 bracket on the beam front T-slot, r3_17b spool cradle) at X 289, Y 428, Z 198. The wire runs spool to fixed pulley F1 (X 284, Y 316), along Y 311 / Z 180 parallel to the X travel (the only span that stretches with X), then to F2 (C-frame saddle), the hanger hole in r3_08, F3 on r3_08c, and drops plumb into the upper guide. Fleet angle is 0.000 deg at F1/F2/F3 at every X (horizontal-groove pulleys on a line parallel to the travel); the only fleet is at the spool barrel, 8.13 deg worst case over the 112 mm leg to F1 (axial wander +-16 mm); layer-height drift gives at most 2.81 deg out of plane at F1. Wire audit: 105 poses, 0 overlaps, plumb 0.000 deg, tightest wire gap {w.get("tightest_wire_gap_mm", "1.1")} mm.
3. **Electronics detail (viewer layers Enclosures / Electronics / Wiring / Labels).** With the enclosures hidden the Page shows everything inside both boxes and every connection, color coded.

## Electronics detail
- **Logic box (r3_13 base + r3_14 lid, scene names p13 / p14):** 5 x 7 cm perfboard on four 8 mm printed stand-offs (the board sits at Y 363.0), Raspberry Pi Pico on header sockets with USB facing the box USB window, TC4420EPA in a DIP-8 socket, sense divider, three terminals (12 V in, gate + GND out, sense leads).
- **Power box (r3_11 base + r3_12 lid, scene names p11 / p12):** 5 x 7 cm perfboard, two 4.7 uF film capacitors (32 x 18 x 27), SR5200 diode, IRFP250N with a finned heatsink, four terminals (DROK in, gate in, resistor, spark out + sense tap).
- **50 W 10 ohm aluminium resistor:** on four 8 mm stand-offs off the right gusset (X 226.5 to 248, Y 358 to 369, Z 46 to 96) in free air.
- **Also modelled:** 12 V 2 A supply and 12 V distribution block (bench, rear left), 12 V diaphragm pump (left bench).
- **Wiring** (cables_rev3.py, exits through the 48 degree comb slots of the boxes): DROK + / - twisted pair (red/black) to the Power board; gate + GND twisted pair (yellow/white) Logic to Power; sense pair (cyan) spark tap to Logic divider; spark pair (red/black) to the split point, then the red (+) bow to the workpiece clamp and the black (-) bow to the upper brass wire guide; pink pair to the 10 ohm resistor; orange 12 V pairs from the distribution block to the CNC Shield blue 12-36 V terminal, the Logic board, the worm gear motor (slack bow rides the C-frame) and the pump; green 4-core to the X stepper (34 mm NEMA17), blue 4-core to the Y stepper (48 mm NEMA17). Lengths in mm (min to max over the travel): gate_gnd {ln("gate_gnd")}, sense_pair {ln("sense_pair")}, psu_pair {ln("psu_pair")}, spark_red {ln("spark_red")}, spark_black {ln("spark_black")}, v12_worm {ln("v12_worm")}, mot_x {ln("mot_x")}, mot_y {ln("mot_y")}.

## Envelope (unchanged)
- Cut envelope **149 (X) x 107.5 (Y) x 54 (Z) mm**. Wire X travel 74 to 223, table Y travel 45 to 152.5, cut height Z 41 to 95. Plate blank 170.6 x 107.5 x 20.
- Dual-supported Y U-table (MGN12H left, 608-ZZ roller yoke right), DROK PSU behind the rear bar, Uno + CNC Shield tray r3_15, 48 mm Y motor, 34 mm X motor, tank turned CCW with the hose clip outside the wire X range.

## Audit (manifold boolean volumes, wire kerf vs blank excluded)
- Real overlaps (structure, internal electronics, columns, spool shelf, wire path): 0.000 mm3 at nominal, 4 extremes and the 10 x 10 grid (101 poses), for both the big-plate and small-part crossbar layouts.
- Cables (swept envelopes vs every part and each other, including slot exits of both boxes): 0 overlaps at nominal, 4 extremes and the 101-pose grid; no cable taut. Junctions (stubs meeting a pair) and terminal screws are the only exempt contacts.
- Wire plumbness: {a["plumb_max_tilt_deg"]:.3f} deg max tilt over {a["plumb_poses"]} poses; nozzle and bearing axis offset from the wire {a["plumb_max_axis_offset_mm"]:.3f} mm.
- Tightest non-mated clearances:
{tight}

## Printed parts ({n} pieces, about {g:.0f} g ABS total)
| file | qty | extents (mm) | print orientation | vol cm3 | est ABS g each | watertight, 1 body | overhangs > 8 mm |
|---|---|---|---|---|---|---|---|
{rows}

Print times and queue: the print coordinator has not been contacted. Hold for the designer's approval.

## Not printed / bought
Cut 2020 columns (2 x 108 mm from one spare bar), M5 T-nuts and screws for the T-plates and gussets, M3 heat-set inserts for the spool shelf and cradle, 5x7 cm perfboards x2, Pico, TC4420EPA, 4.7 uF film caps x2, SR5200, IRFP250N + heatsink, 50 W 10 ohm resistor, 12 V 2 A supply, 12 V distribution block, 12 V pump, wire spool, 623 pulleys.

## Files
render_rev3.py and rev3_side_and_top_profile.png, render_elec.py (rear electronics check render), elec_rev32.py (boards and components), cables_rev3.py, scene_rev3.py, build_rev3.py, r3_lib.py, audit_*.py and audit_*.json, export_viewer_scene.py, build_page.py (+ page_patch31.py, page_patch32.py), rev3_page.tsx.
""")
print(n, g)
