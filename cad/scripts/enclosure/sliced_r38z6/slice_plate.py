#!project files
import hashlib, json, re, subprocess, math
from pathlib import Path
import numpy as np
import trimesh

OUT = Path(__file__).resolve().parent
SRC = OUT.parent
SLICER = "project files"
PROFILE = Path("project files")
PARTS = {
 "base": ("r3_17a_unified_enclosure_base_x1.stl", "55cfdd78f6274b3154f6809555f8fff9", 90),
 "lid": ("r3_17b_unified_enclosure_lid_x1.stl", "86d7b9f253aba09d5c68ec594dda12e8", -90),
}
BRIM = 8
X0 = 56.0
meshes = {}
layout = {}
for name, (fn, md5, angle) in PARTS.items():
 p = SRC / fn
 assert hashlib.md5(p.read_bytes()).hexdigest() == md5, fn
 m = trimesh.load(p, force="mesh")
 # Canonical STLs are stored in assembly coordinates. Apply the documented print orientation.
 m.apply_transform(trimesh.transformations.rotation_matrix(np.deg2rad(angle), [1, 0, 0]))
 m.apply_scale([1.006, 1.006, 1.0])
 m.apply_translation(-m.bounds[0])
 meshes[name] = m

gap = 22.0
total_y = sum(m.extents[1] for m in meshes.values()) + gap
y = 150.0 - total_y / 2
files = []
for name, m in meshes.items():
 m.apply_translation([X0, y, 0])
 fn = OUT / f"r3_17{'a' if name == 'base' else 'b'}_{name}_xy1006_placed.stl"
 m.export(fn)
 files.append(str(fn))
 bottom = (np.abs(m.triangles[:, :, 2]).max(axis=1) < 1e-4) & (m.face_normals[:, 2] < -.99)
 layout[name] = dict(file=fn.name, source=PARTS[name][0], md5=PARTS[name][1],
   rotation_x_deg=PARTS[name][2], bounds=m.bounds.round(4).tolist(),
   extents=m.extents.round(4).tolist(), center=((m.bounds[0]+m.bounds[1])/2).round(4).tolist(),
   bed_contact_area=round(float(m.area_faces[bottom].sum()), 2))
 y += m.extents[1] + gap

lo = np.min([m.bounds[0] for m in meshes.values()], axis=0)
hi = np.max([m.bounds[1] for m in meshes.values()], axis=0)
F = math.floor(lo[1] - BRIM - 1)
R = math.ceil(max(250, hi[0] + BRIM + 1))
g29 = f"G29 L55 R{R} F{F} B290"

cfg = {}
for line in PROFILE.read_text().splitlines():
 if " = " in line and not line.lstrip().startswith("#"):
  k, v = line.split(" = ", 1)
  cfg[k.strip()] = v.strip()

SEP = chr(92) + "n"
start = cfg["start_gcode"].split(SEP)
start[0] = "; FT-5 Rev 3.8z6 wire EDM enclosure, one base and one lid, ABS 0.6 nozzle, 0.20 mm, 30% gyroid, 8 mm outer brim, XY 100.6% ABS shrink comp"
start = [g29 if l.startswith("G29 ") else l for l in start]
cfg["start_gcode"] = SEP.join(start)
cfg["end_gcode"] = cfg["end_gcode"].replace(
 "M104 S0 ; hold hotend 150C for back-to-back printing", "M104 S0 ; hotend fully off").replace(
 "M140 S0 ; hold bed 95C for back-to-back printing", "M140 S0 ; bed fully off")
cfg.update({
 "fill_density": "30%", "fill_pattern": "gyroid",
 "brim_type": "outer_only", "brim_width": str(BRIM), "brim_separation": "0",
 "skirts": "0", "support_material": "0", "raft_layers": "0",
 "temperature": "255", "first_layer_temperature": "255",
 "bed_temperature": "95", "first_layer_bed_temperature": "95",
 "external_perimeters_first": "0",
 "bridge_fan_speed": "55", "overhang_fan_speed_0": "55",
 "enable_dynamic_fan_speeds": "0",
 "min_fan_speed": "20", "max_fan_speed": "55", "fan_always_on": "0",
 "xy_size_compensation": "0", "elefant_foot_compensation": "0",
 "filament_shrinkage_compensation_xy": "0%", "filament_shrinkage_compensation_z": "0%",
})
final = OUT / "ft5_abs_r38z6_enclosure.ini"
NL = chr(10)
final.write_text(NL.join(["# FT-5 Marlin 2.1.3, Rev 3.8z6 enclosure ABS", "# Input STLs were pre-scaled XY x1.006, Z x1.0; do not apply shrinkage a second time."] + [f"{k} = {v}" for k, v in cfg.items()] + [""]))
(OUT / "layout.json").write_text(json.dumps(dict(parts=layout, g29=g29, scale=[1.006,1.006,1.0]), indent=2))

project = OUT / "r38z6_enclosure_plate.3mf"
subprocess.run([SLICER, "--load", str(final), "--merge", "--dont-arrange", "--export-3mf", "-o", str(project)] + files, check=True)
gcode = OUT / "r38z6_enclosure_base_lid_x1_abs.gcode"
subprocess.run([SLICER, "--load", str(final), "--export-gcode", "-o", str(gcode), str(project)], check=True)
print(json.dumps(layout, indent=2))
print(g29)
