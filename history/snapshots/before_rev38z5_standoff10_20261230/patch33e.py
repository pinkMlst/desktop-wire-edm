import re
P="project files"
# ---------- rev33_parts: new riser + wedge ----------
p=P+"rev33_parts.py"; s=open(p).read()
a=s.index("def build_17b():")
new='''def build_17b():
    """Spool riser (Rev 3.3d): slab on the beam rear face (single M5 into the beam rear T-slot) + slim column in the lane + 45 deg flare to an R14 boss.
    The M8 axle bore is yawed about Z (PSI) so the spool centre plane aims at F1; the bolt head sits in a counterbore perpendicular to the axle on the FRONT face
    (up-facing floor when printed Y-rear face down). The spool seat on the rear is the printed wedge washer r3_17c. Prints Y-rear face down, support-free."""
    s, r = SLAB, RISER; zc = SPOOL_Z; xm = RISER_X; bx = BOSS_R
    zf0 = 176.0
    prof = [(s["x0"], s["z0"]), (s["x1"], s["z0"]), (s["x1"], s["z1"]), (r["x1"], s["z1"]), (r["x1"], zf0), (xm + bx, zf0 + (xm + bx - r["x1"])), (xm + bx, zc),
            (xm - bx, zc), (xm - bx, zf0 + (r["x0"] - (xm - bx))), (r["x0"], zf0), (r["x0"], s["z1"]), (s["x0"], s["z1"])]
    m = prism_xz(prof, r["y0"], r["y1"]) + box(s["x0"], s["x1"], s["y0"], r["y0"] + 0.01, s["z0"], s["z1"])
    m += cyl_y(2 * bx, r["y0"], r["y1"], xm, zc)
    m -= cyl_y(M5, s["y0"] - 1, r["y1"] + 1, xm, BOX_Z)                    # single M5 into the beam rear T-slot
    s_front = -(r["y1"] - r["y0"]) / math.cos(PSI)                           # axle position where it crosses the front face (Y 350)
    m -= axle_cyl(M8, s_front - 6.0, 3.0)                                    # yawed M8 axle bore
    m -= axle_cyl(15.6, s_front - 8.0, s_front + 4.0)                        # bolt-head counterbore, floor perpendicular to the axle (4 mm below the front face on the axis)
    return m

def build_17c():
    """Wedge washer: Y=360 plane (riser rear face) on one side, seat plane perpendicular to the yawed axle on the other. Prints seat face down."""
    w = axle_cyl(WEDGE_OD, -9.0, WEDGE_T0) ^ box(100.0, 200.0, AXLE_Y_REAR, AXLE_Y_REAR + 40.0, 150.0, 250.0)
    w -= axle_cyl(M8, -10.0, WEDGE_T0 + 2.0)
    return w

'''
b=s.index("# ================= export =") if "# ================= export =" in s else len(s)
s=s[:a]+new+s[b:]
if "import math" not in s.split("\n",12)[0:12].__str__(): s="import math\n"+s
open(p,"w").write(s)
# ---------- build_rev3: compact build_17, PARTS, ROT ----------
p=P+"build_rev3.py"; s=open(p).read()
a=s.index("def build_17():"); b=s.index("def build_17b():") if "def build_17b():" in s else None
print("b17b in build_rev3:", b)
end=s.index("\n\n", s.index("m -= cyl_z(M3T, s[\"z1\"] - 5, s[\"z1\"] + 1, F0[0], F0[1])"))
new17='''def build_17():
    """Compact single-idler F1 bracket (Rev 3.3d): front plate on the beam front T-slot (M5 x2), shelf at Z 158..164 carrying the F1 stand-off, 45 deg front gusset.
    YZ profile extruded along X (prints on the X-min face, no overhangs)."""
    s = SHELF; X0, X1 = s["x0"], s["x1"]
    prof = [(s["y0"], s["z0"]), (s["y1"], s["z0"]), (s["y1"], s["z1"]), (s["y0"], s["z1"])]
    m = prism_yz(prof, X0, X1)
    m += prism_yz([(315.0, 128.0), (320.0, 128.0), (320.0, s["z0"] + 0.01), (315.0, s["z0"] + 0.01)], X0, X1)
    m += prism_yz([(s["y0"], s["z0"] + 0.01), (315.0, s["z0"] + 0.01), (315.0, s["z0"] - (315.0 - s["y0"]))], X0, X1)     # 45 deg gusset under the front of the shelf
    for xx in (F1[0] - 10.0, F1[0] + 10.0):
        m -= cyl_y(M5, 314.0, 321.0, xx, 138)                          # to beam front T-slot
    m -= cyl_z(M3T, s["z1"] - 5, s["z1"] + 1, F1[0], F1[1])           # F1 stand-off pilot (heat-set insert)
    return m
'''
s=s[:a]+new17+s[end:]
s=s.replace('    ("r3_17b_spool_riser_x1.stl",                   R33.build_17b, "auto", 1),','    ("r3_17b_spool_riser_x1.stl",                   R33.build_17b, "auto", 1),\n    ("r3_17c_spool_wedge_washer_x1.stl",            R33.build_17c, "axle_up", 1),')
s=s.replace("def check_overhangs(tm):","ROT['axle_up'] = [[math.cos(PSI), -math.sin(PSI), 0], [0, 0, 1], [-math.sin(PSI), -math.cos(PSI), 0]]   # seat plane (perpendicular to the yawed axle) on the bed\ndef check_overhangs(tm):",1)
open(p,"w").write(s)
# ---------- scene ----------
p=P+"scene_rev3.py"; s=open(p).read()
old=s[s.index("    stat = [(sp[\"xs\"], F0[1]"):s.index("    span = [(F1[0], Y_RUN, Z_RUN)")]
s=s.replace(old,'    stat = [(sp["xs"], sp["y"], Z_RUN)] + arc_pts(F1, F_R, 90 - math.degrees(PSI), -90, lambda a, b: (a, b, Z_RUN), 14)\n')
a=s.index('    spool = (cyl_y(SP_FL_D'); b=s.index('    def pulz(cx_, cy_):')
newsp='''    s0 = WEDGE_T0 + SP_STACK; s1 = s0 + SP_W
    spool = (axle_cyl(SP_FL_D, s0, s0 + 2) + axle_cyl(SP_FL_D, s1 - 2, s1) + axle_cyl(SP_BARREL_D, s0, s1)) - axle_cyl(SP_BORE, s0 - 1, s1 + 1, 48)
    add("spool_supply", spool, "hw", "#ffa94d", "", "28 AWG supply spool (assumed 48x32, bore 10), yawed to aim at F1", SGP)
    s_front = -(RISER["y1"] - RISER["y0"]) / math.cos(PSI); s_floor = s_front + 4.0
    add("bolt_spool", axle_cyl(8, s_floor - 0.01, s1 + 13.0), "hw", COL["hw"], "", "M8x65 axle bolt (cantilever from the riser, yawed)", SGP)
    add("bolthead_spool", axle_cyl(15, s_floor - 5.3, s_floor, 6), "hw", COL["hw"], "", "axle bolt head (in the riser counterbore)", SGP)
    add("nut_adjust", axle_tube(14.4, 8.0, s1 + 0.2, s1 + 6.7, 6), "hw", "#fcc419", "", "drag adjuster nut", SGP)
    add("nut_lock", axle_tube(14.4, 8.0, s1 + 6.7, s1 + 13.0, 6), "hw", COL["hw"], "", "lock nut", SGP)
'''
s=s[:a]+newsp+s[b:]
s=s.replace('for nm_, P_F, lab_ in (("F1", F1, "F1 623 V-groove pulley (stationary, turns the wire to run along X)"), ("F0", F0, "F0 623 V-groove pulley (stationary, turns the wire from +X to -Y)")):','for nm_, P_F, lab_ in (("F1", F1, "F1 623 V-groove pulley (stationary, the spool aims straight at it; turns the wire to run along -X)"),):')
s=s.replace('add("p17", B.build_17(), "print", COL["post"], "", "r3_17 fairlead bridge (F0 + F1)", SGP, "r3_17")','add("p17", B.build_17(), "print", COL["post"], "", "r3_17 compact F1 bracket (single idler)", SGP, "r3_17")')
s=s.replace('add("p17b", R33.build_17b(), "print", COL["post"], "", "r3_17b spool riser + slab (beam rear T-slot)", SGP, "r3_17b")','add("p17b", R33.build_17b(), "print", COL["post"], "", "r3_17b spool riser + slab (beam rear T-slot, yawed axle)", SGP, "r3_17b")\n    add("p17c", R33.build_17c(), "print", COL["post"], "", "r3_17c spool wedge washer (seat perpendicular to the yawed axle)", SGP, "r3_17c")')
s=s.replace('("beam","railX"),','("beam","railX"),("p17b","p17c"),("p17b","bolt_spool"),("p17b","bolthead_spool"),("p17c","bolt_spool"),("bolt_spool","bolthead_spool"),("bolt_spool","nut_adjust"),("bolt_spool","nut_lock"),("nut_adjust","nut_lock"),',1)
open(p,"w").write(s)
# ---------- audit_wire ----------
p=P+"audit_wire.py"; s=open(p).read()
s=s.replace('{"pul_F0", "so_F0", "bolt_F0", "pul_F1"','{"pul_F1"')
s=s.replace('sp = SPOOL; L = (F0[0] - sp["xs"])','sp = SPOOL; L = math.hypot(F1_TAN[0] - sp["xs"], F1_TAN[1] - sp["y"])')
s=s.replace("spool_to_F0_mm=round(L, 1)","spool_to_F1_tangent_mm=round(L, 1), spool_yaw_deg=round(math.degrees(PSI), 3), wire_exit_to_F1_tangent_offset_mm=0.0")
open(p,"w").write(s)
