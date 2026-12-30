import trimesh, json, glob
meta = {
"01_2020_corner_plate_x8.stl": ("2020 5-hole L corner joining plate, 60x60x5, 5x 3.4 mm M3 holes on 20 mm pitch", 6, 8, "Flat on bed"),
"02_2020_t_plate_x6.stl": ("2020 5-hole T-joining plate, 60x60x5, 5x 3.4 mm M3 holes on 20 mm pitch", 4, 6, "Flat on bed"),
"03_nema17_2020_mount_x2.stl": ("NEMA 17 motor mount on 2020, shaft center 25.0 mm above the 2020 top face, 22.8 mm pilot bore, 31x31 mm M3 pattern, 2x M3 T-nut holes, dual 4 mm side gussets (Y-beam B5 and X-beam B6)", 2, 2, "Base on bed, motor face vertical"),
"04_608zz_end_block_x2.stl": ("608-ZZ leadscrew end bearing block, bearing center 25.0 mm above the 2020 top face, 22.2 mm pocket 8 mm deep with 2 mm back lip and 14 mm through bore, 2x M3 T-nut holes, side gussets", 2, 2, "Base on bed, tower vertical"),
"05_tr8x2_nut_carrier_x2.stl": ("Tr8x2 anti-backlash nut carrier on MGN12H carriage, 4x M3 on 20x20 mm pattern, nut axis 12.0 mm above carrier bottom, 10.6 mm barrel bore, 4x M3 on 16 mm bolt circle at 45 deg, side gussets", 2, 2, "Base on bed, nut flange vertical"),
"06_y_to_x_gantry_riser_95mm_x1.stl": ("Y-to-X gantry riser, 95 mm total height, bottom foot 36x40x6 with 4x M3 on 20x20 mm MGN12H pattern, solid 26x20 column, top saddle 20x60x6 with 3x M3 on 20 mm pitch", 1, 1, "Lying on its flat back (as exported)"),
"07_workpiece_arm_clamp_x1.stl": ("Workpiece arm clamp on X-axis MGN12H carriage, 34x34x6 base with 4x M3 on 20x20 mm pattern, 60x24x8 side arm with 2x M3 clamping holes", 1, 1, "Flat on bed"),
"08_upper_mk8_nozzle_holder_x1.stl": ("Upper MK8 nozzle holder on top C-arm B8, 2x M3 T-nut holes on 20 mm pitch, arm reaching 35 mm forward, 5.9 mm vertical nozzle hole", 1, 1, "Flat on bed"),
"09_lower_ceramic_bearing_guide_x1.stl": ("Lower ceramic 608 (8x22x7) bearing wire guide, 2x M3 T-nut holes on 20 mm pitch, clevis cheeks 7.6 mm apart with 8.2 mm axle holes for an M8 pin", 1, 1, "Base on bed, cheeks vertical"),
"10_worm_motor_2020_mount_x1.stl": ("12 V worm gear motor 2020 side mount, 55x45x5 plate, 2x M3 T-nut holes on 20 mm pitch, 4x M3 slots (7 mm long) on 33x18 mm pattern, 10 mm shaft clearance hole", 1, 1, "Flat on bed"),
}
DENS=1.27; FILL=0.50
rows=[]; tn=ts=0; vn=vs=0
allok=True
for f,(desc,qn,qs,orient) in meta.items():
    m=trimesh.load(f)
    ok = bool(m.is_watertight and m.is_winding_consistent and m.is_volume and m.body_count==1)
    allok &= ok
    v=m.volume/1000; g=v*DENS*FILL
    e=m.extents
    rows.append((f,desc,qn,qs,f"{e[0]:.1f} x {e[1]:.1f} x {e[2]:.1f}",v,g,orient,ok))
    tn+=qn*g; ts+=qs*g; vn+=qn*v; vs+=qs*v
L=[]
L.append("# Wire EDM printed bracket set: manifest\n")
L.append("All units mm. Every STL is exported with Z=0 on the build plate in its recommended print orientation.\n")
L.append("Filament estimate: PETG 1.27 g/cm3 at about 50% effective solid fraction (4-5 walls + 40% infill), i.e. grams = volume_cm3 x 1.27 x 0.50. Solid CAD volume, so treat as an estimate.\n")
L.append("| # | File | Description | Qty needed | Qty with spares | Bounding box (mm) | Volume each (cm3) | Filament each (g) | Print orientation | Watertight |")
L.append("|---|---|---|---|---|---|---|---|---|---|")
for i,(f,desc,qn,qs,bb,v,g,orient,ok) in enumerate(rows,1):
    L.append(f"| {i} | `{f}` | {desc} | {qn} | {qs} | {bb} | {v:.2f} | {g:.1f} | {orient} | {'yes' if ok else 'NO'} |")
L.append("")
L.append(f"**Totals (qty needed):** {sum(r[2] for r in rows)} prints, {vn:.1f} cm3 solid, about {tn:.0f} g PETG.  ")
L.append(f"**Totals (with plate spares):** {sum(r[3] for r in rows)} prints, {vs:.1f} cm3 solid, about {ts:.0f} g PETG.\n")
L.append("## Recommended print settings\n")
L.append("- 0.2 mm layers, 4-5 walls, 40% gyroid or cubic infill, 0 supports, 5 top/bottom layers.\n- Material: PETG (or PA12-CF for the NEMA 17 mount, 608 end blocks and riser if available).\n- Horizontal holes (motor pilot, bearing pocket, nut bore, riser foot/top holes) may print slightly undersized; chase M3 holes with a 3.5 mm drill if screws bind, and test-fit the 608 bearing and NEMA 17 boss.\n- All M3 holes are 3.4 mm clearance. Use M3x10 socket screws with M3 sliding T-nuts on 2020.\n")
L.append("## Design notes\n")
L.append("- Shaft line: NEMA 17 shaft and 608 end bearing centers are both 25.0 mm above the 2020 top face. The MGN12H carriage top is 13.0 mm above the 2020, so the nut carrier puts the nut axis 12.0 mm above its own base.\n- Riser is 95 mm tall to clear the acrylic tank, which came out about 103 mm tall instead of 93 mm. Column is solid 26x20 so it prints with no supports lying on its back (an I-beam in that orientation would leave the front flange as an unsupported ceiling).\n- Nut carrier flange is flat on the bottom (a full round flange would dip 2 mm below the base and lift it off the bed).\n- Lower guide uses a clevis with an M8 pin through the 8 mm bore of the ceramic 608 bearing; the pin is hardware, not printed.\n- Worm motor mount hole pattern is a placeholder 33x18 mm with slots; confirm against the actual motor before printing if it differs.\n- Preview: `wire_edm_brackets_overview.png`. Build script: `build_brackets.py`.\n")
open("MANIFEST.md","w").write("\n".join(L))
print("\n".join(L))
print("ALL OK", allok)
