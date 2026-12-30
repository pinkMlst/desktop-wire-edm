import sys, json, base64, pickle, re
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *

S = sc.build("plate")
def tm(m):
    me = m.to_mesh()
    return trimesh.Trimesh(np.asarray(me.vert_properties)[:, :3], np.asarray(me.tri_verts), process=False)

# =========================================================
# 1. Build X-Gantry scene36 (for XG canvas + offline HTML)
# =========================================================
old = pickle.load(open("project files", "rb"))
M = dict(old)
for n in ("p08", "p08c", "p08d", "p08e", "p08f", "p09", "p09b", "p09d_A", "p09d_B", "p10", "ctie_f0", "ctie_f1"):
    M[n] = tm(S[n].man)
# Update r3_10 mounting bolts (2 x M3x16 into 5.80 mm recessed hex pockets on r3_08 rear)
for i, xx in enumerate(B.TK_MOUNT_X):
    b = cyl_y(3.0, 284.0, 300.0, xx, B.TK_MOUNT_Z, 32) + cyl_y(5.5, 281.5, 284.0, xx, B.TK_MOUNT_Z, 32)
    M[f"mnt_bolt{i}"] = tm(b)
    M[f"mnt_nut{i}"] = tm(B.hexprism_y(5.43, 297.2, 299.6, xx, B.TK_MOUNT_Z))
# Update dowels (2 x 4.99x16 steel dowels at XC+-13, Y=303.5, Z=162..178)
for i, xx in enumerate((XC - 13.0, XC + 13.0)):
    M[f"dowel{i}"] = tm(cyl_z(4.99, 162.0, 178.0, xx, B.DOWEL_Y, 32))

for tag in ["front", "rear"]:
    M["m8_" + tag] = trimesh.util.concatenate([M["bolt_" + tag], M["bolthead_" + tag]])

G = [
 ('p08',['p08'],'r3_08 moving C-frame carriage (5.80mm hex pockets, 5.08mm dowels)','printed','#e8590c'),
 ('p08d',['p08d'],'r3_08d upper arm (10x 5.80mm M3 captive-nut slots)','printed','#f76707'),
 ('p08c',['p08c'],'r3_08c upper nozzle holder (solid single-nozzle, M3x16 behind stem)','printed','#ffa94d'),
 ('p09',['p09'],'r3_09 lower under-pass arm (45 deg chamfers + 2x 5.80mm captive nuts)','printed','#d9480f'),
 ('p08e',['p08e'],'r3_08e X nut tower (Rev 3.5f)','printed','#c92a2a'),
 ('p08f',['p08f'],'r3_08f spool cradle (5.18mm dowels + 2x 5.80mm top-drop captive nuts)','printed','#1971c2'),
 ('p09b',['p09b'],'r3_09b rear ABS return pulley','printed','#ae3ec9'),
 ('p09d_A',['p09d_A'],'r3_09d V-groove ceramic retainer flange (-X, 8.2x11.5 spacer)','printed','#0ca678'),
 ('p09d_B',['p09d_B'],'r3_09d V-groove ceramic retainer flange (+X, 8.2x11.5 spacer)','printed','#66a80f'),
 ('p10',['p10'],'r3_10 worm take-up bracket (Rev 3.6 clean rounded redesign)','printed','#e64980'),
 ('carX',['carX'],'MGN12H carriage block (X rail)','hardware','#2f9e44'),
 ('nutX',['nutX_flange','nutX_body','nutX_spring','nutX_preload'],'T8 (Tr8x2) brass anti-backlash nut, 4 pieces','hardware','#d9a441'),
 ('nboltsX',['nboltX0','nboltX1','nboltX2'],'3 x M3 x 10 nut flange bolts','hardware','#868e96'),
 ('dowels',['dowel0','dowel1'],'2 x 4.99 x 16 mm steel dowels (no vertical screws)','hardware','#adb5bd'),
 ('cties',['ctie_f0','ctie_f1'],'2 x M3 x 20 cradle tie bolts (hanger front into 5.80mm captive nuts)','hardware','#495057'),
 ('mntbolts',['mnt_bolt0','mnt_bolt1','mnt_nut0','mnt_nut1'],'2 x M3 x 16 bolts + M3 nuts in 5.80mm hex pockets (r3_10 to r3_08)','hardware','#343a40'),
 ('spool_supply',['spool_supply'],'Supply wire spool (11.43 mm ID / 48.77 mm OD)','hardware','#ffa94d'),
 ('bolt_spool',['bolt_spool'],'M8 x 60 spool axle bolt','hardware','#868e96'),
 ('nut_adjust',['nut_adjust'],'M8 nylon-lock nut (spool axle)','hardware','#343a40'),
 ('felt_spool',['felt_spool'],'Felt drag washer (left)','hardware','#a47148'),
 ('washer_spool',['washer_spool'],'M8 plain washer (right)','hardware','#ced4da'),
 ('pul_F3',['pul_F3'],'F3 623 V-groove pulley (top of nozzle holder)','hardware','#e9ecef'),
 ('bolt_F3',['bolt_F3','nut_F3'],'M3 x 16 F3 axle bolt + M3 nut','hardware','#868e96'),
 ('nozzle_power',['nozzle_power'],'MK8 brass nozzle, power feed (only nozzle on r3_08c)','hardware','#fab005'),
 ('ring',['ring_terminal','washer_m6','nut_m6'],'Ring terminal (-) + M6 washer + M6 thin nut','hardware','#212529'),
 ('lead_black',['lead_black'],'Black 18 AWG (-) lead to power nozzle','hardware','#495057'),
 ('brg_front',['brg_front'],'608-2RS ceramic bearing (lower guide)','hardware','#f1f3f5'),
 ('m8_front',['m8_front','nut_front'],'M8 x 25 bolt + nut, ceramic bearing axle','hardware','#868e96'),
 ('m8_rear',['m8_rear','nut_rear'],'M8 x 25 bolt + nut, return pulley axle','hardware','#adb5bd'),
 ('motor_take',['motor_take'],'5840-31ZY worm gearmotor (upright)','hardware','#212529'),
 ('shaft_take',['shaft_take'],'5840-31ZY dual 8 mm D shafts','hardware','#ced4da'),
 ('spool_take',['spool_take'],'Take-up spool (plastic) on +X shaft','hardware','#4dabf7'),
 ('wire_sup',['wire_sup_carr'],'Supply wire: spool to F3, wrap, plumb drop','wire','#f59f00'),
 ('wire_cut',['wire_cut'],'Cutting wire (plumb, between guides)','wire','#fab005'),
 ('wire_ret',['wire_return'],'Spent wire: under-pass, up the stem, to take-up','wire','#e03131'),
]

Q = 0.02
items = []; vs = []; ids = []; vo = 0; io = 0
for gid, names, label, grp, col in G:
    V = []; F = []; off = 0
    for n in names:
        m = M[n]; V.append(np.asarray(m.vertices)); F.append(np.asarray(m.faces) + off); off += len(m.vertices)
    V = np.vstack(V); F = np.vstack(F)
    Vu, inv = np.unique(np.round(V, 4), axis=0, return_inverse=True)
    Fu = inv.reshape(-1)[F.reshape(-1)]
    assert len(Vu) < 65535, f"{gid} too many verts {len(Vu)}"
    q = np.clip(np.round(Vu / Q), 0, 65535).astype("<u2")
    ids.append(Fu.astype("<u2").reshape(-1))
    items.append(dict(id=gid, label=label, grp=grp, c=col, vo=vo, vn=len(Vu), io=io, tn=len(Fu),
                      bb=[np.round(Vu.min(0), 2).tolist(), np.round(Vu.max(0), 2).tolist()]))
    vs.append(q.reshape(-1)); vo += len(Vu); io += len(Fu)

v64_xg = base64.b64encode(np.concatenate(vs).tobytes()).decode()
i64_xg = base64.b64encode(np.concatenate(ids).tobytes()).decode()
items_json = json.dumps(items, separators=(",", ":"))
print(f"XG packed: {len(items)} items, {vo} verts, {io//3} tris")

# Patch Standalone XG .tsx
xg_src = open("project files").read()
xg_lines = xg_src.split("\n")
assert xg_lines[2].startswith("const ITEMS: any[] = ")
assert xg_lines[3].startswith('const V64 = "')
assert xg_lines[4].startswith('const I64 = "')
xg_lines[2] = f"const ITEMS: any[] = {items_json};"
xg_lines[3] = f'const V64 = "{v64_xg}";'
xg_lines[4] = f'const I64 = "{i64_xg}";'
xg_out = "\n".join(xg_lines)
xg_out = xg_out.replace("Rev 3.5f", "Rev 3.6").replace("Rev 3.5e", "Rev 3.6")
open("project files", "w").write(xg_out)
print("Wrote xg_rev36.tsx:", len(xg_out), "bytes")

# Patch Offline HTML
html_src = open("project files").read()
html_out = re.sub(r"const ITEMS = [.*?];", lambda _: f"const ITEMS = {items_json};", html_src, count=1, flags=re.S)
html_out = re.sub(r'const V64 = "[^"]*";', lambda _: f'const V64 = "{v64_xg}";', html_out, count=1)
html_out = re.sub(r'const I64 = "[^"]*";', lambda _: f'const I64 = "{i64_xg}";', html_out, count=1)
assert html_out != html_src, "HTML regex did not match!"
html_out = html_out.replace("Rev 3.5f", "Rev 3.6").replace("Rev 3.5e", "Rev 3.6").replace("Rev 3.5 Wire EDM", "Rev 3.6 Wire EDM")
open("project files", "w").write(html_out)
print("Updated offline HTML:", len(html_out), "bytes")

# =========================================================
# 2. Patch Master 3D Assembly .tsx (update changed parts, remove nozzle_guide & cscrew_f0/f1, preserve META.wires = [])
# =========================================================
m_src = open("project files").read()
L = m_src.split("\n")
idx = L[2].find('{"items"')
META = json.loads(L[2][idx:L[2].rfind("}") + 1])
V_old = np.frombuffer(base64.b64decode(L[3].split('"')[1]), dtype="<u2").reshape(-1, 3)
I_old = np.frombuffer(base64.b64decode(L[4].split('"')[1]), dtype="<u2")

orig_order = [x["n"] for x in META["items"]]
remove_set = {"nozzle_guide", "cscrew_f0", "cscrew_f1"}
changed_set = {"p05", "p06", "p08", "p08c", "p08d", "p08f", "p09", "p09d_A", "p09d_B", "p10", "ctie_f0", "ctie_f1"}

# Note: p05 and p05b are mirrored in build_rev3/scene_rev3? Let's check! In scene_rev3, S["p05"] is ALREADY mirrored by Rev 3.4 Option 2 at end of sc.build("plate")!
# Verify p05 bounding box vs old master p05 bounding box to be 100% sure!
items_sorted = sorted(META["items"], key=lambda x: x["vo"])
new_items = []; newV = []; newI = []; vo = 0; io = 0
for it in items_sorted:
    n = it["n"]
    if n in remove_set:
        print(f"  REMOVED stale mesh from Master: {n}")
        continue
    if n in changed_set:
        t = to_tm(S[n].man)
        Vu, inv = np.unique(np.round(t.vertices, 4), axis=0, return_inverse=True)
        F = inv.reshape(-1)[t.faces.reshape(-1)]
        q = np.round((Vu + 130.0) * 100.0).astype("<u2")
        assert len(Vu) < 65535, f"Master {n} too many verts {len(Vu)}"
        old_bb = V_old[it["vo"]:it["vo"] + it["vn"]] / 100.0 - 130.0
        new_bb = q / 100.0 - 130.0
        print(f"  UPDATED Master {n:8s}: old={np.round(old_bb.min(0),1).tolist()}..{np.round(old_bb.max(0),1).tolist()} -> new={np.round(new_bb.min(0),1).tolist()}..{np.round(new_bb.max(0),1).tolist()}")
    else:
        q = V_old[it["vo"]:it["vo"] + it["vn"]]
        F = I_old[3 * it["io"]:3 * (it["io"] + it["tn"])]
    it["vo"] = vo; it["vn"] = len(q); it["io"] = io; it["tn"] = len(F) // 3
    newV.append(q.reshape(-1)); newI.append(np.asarray(F, dtype="<u2"))
    vo += len(q); io += len(F) // 3
    new_items.append(it)

kept_order = [n for n in orig_order if n not in remove_set]
META["items"] = sorted(new_items, key=lambda x: kept_order.index(x["n"]))
META["nv"] = vo; META["nt"] = io
META["wires"] = []

L[2] = L[2][:idx] + json.dumps(META, separators=(",", ":")) + L[2][L[2].rfind("}") + 1:]
L[3] = L[3][:L[3].find('"') + 1] + base64.b64encode(np.concatenate(newV).astype("<u2").tobytes()).decode() + L[3][L[3].rfind('"'):]
L[4] = L[4][:L[4].find('"') + 1] + base64.b64encode(np.concatenate(newI).astype("<u2").tobytes()).decode() + L[4][L[4].rfind('"'):]
m_out = "\n".join(L)
open("project files", "w").write(m_out)
print(f"Wrote master_rev36.tsx: {len(META['items'])} items, {vo} verts, {io} tris, wires={META['wires']}")
