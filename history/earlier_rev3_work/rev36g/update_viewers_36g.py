import sys, json, re, base64
import numpy as np, trimesh
sys.path.insert(0, "project files")
import r3_lib as L, build_rev3 as B, scene_rev3 as S

R = "project files"
sc = S.build(variant="plate")

# Build simplified display mesh for p08d (~4500 tris, ~0.5 mm chord tolerance) + exact meshes for all other updated scene items
def man_to_pf(man, target_tris=None):
    tm = L.to_tm(man)
    if target_tris and len(tm.faces) > target_tris:
        try:
            tm = tm.simplify_quadric_decimation(face_count=target_tris)
        except Exception as e:
            print("simplify warn:", e)
    Vu, inv = np.unique(np.round(tm.vertices, 4), axis=0, return_inverse=True)
    F = inv.reshape(-1)[tm.faces.reshape(-1)].reshape(-1, 3)
    return Vu, F

updated_names = [
    "p08", "p08c", "p08d", "p09", "p10",
    "motor_take", "shaft_take", "spool_take",
    "nozzle_power", "ring_terminal", "washer_m6", "nut_m6", "lead_black",
    "bolt_F3", "wire_return"
]
mesh_map = {}
for nm in updated_names:
    if nm in sc:
        mesh_map[nm] = man_to_pf(sc[nm].man, target_tris=4500 if nm == "p08d" else None)
        print(f"mesh {nm:14s}: verts={len(mesh_map[nm][0]):5d} tris={len(mesh_map[nm][1]):5d}")


# Add composite XG items: ring, wire_ret, mntbolts
mesh_map["ring"] = man_to_pf(sc["ring_terminal"].man + sc["washer_m6"].man + sc["nut_m6"].man)
mesh_map["wire_ret"] = mesh_map["wire_return"]
mb = None
def add_b(m_):
    global mb
    mb = m_ if mb is None else mb + m_
# 4 x M3x14 r3_08 -> r3_08d
for dx, zz in B.HANGER_ROWS:
    for sgn in (-1, 1):
        add_b(L.cyl_y(3.0, 286.0, 300.0, L.XC + sgn*dx, zz, 16) + L.cyl_y(5.5, 300.0, 303.0, L.XC + sgn*dx, zz, 16))
# 4 x M3x14 r3_08c -> r3_08d
for yy in B.NH_Y_36:
    for sgn in (-1, 1):
        add_b(L.cyl_z(3.0, 180.0, 194.0, L.XC + sgn*7.0, yy, 16) + L.cyl_z(5.5, 177.0, 180.0, L.XC + sgn*7.0, yy, 16))
# 2 x M3x16 r3_08 -> r3_09
for zz in B.P09_BOLT_Z:
    add_b(L.cyl_y(3.0, 284.0, 300.0, L.XC, zz, 16) + L.cyl_y(5.5, 300.0, 303.0, L.XC, zz, 16))
# 3 x M3x12 r3_10 -> r3_08
for xx, zz in B.TK_BOLTS_36G:
    add_b(L.cyl_y(3.0, 287.0, 299.0, xx, zz, 16) + L.cyl_y(5.5, 284.0, 287.0, xx, zz, 16))
# 4 x M4x12 gearbox bolts
for dy in (-14.0, 14.0):
    for dz in (-11.0, 29.0):
        add_b(L.cyl_x(4.0, 134.0, 139.6, L.TK_Y + dy, L.TK_Z + dz, 16) + L.cyl_x(7.6, 137.2, 139.6, L.TK_Y + dy, L.TK_Z + dz, 16))
mesh_map["mntbolts"] = man_to_pf(mb)

def rebuild_buffers(items, V, I, key, qfun, index_is_count):
    newV = []; newI = []; vo = 0; io = 0
    order = sorted(range(len(items)), key=lambda i: items[i]["vo"])
    replaced = []
    for i in order:
        it = items[i]
        name = it[key]
        if name in mesh_map:
            Pi, Fi = mesh_map[name]
            q = qfun(Pi)
            assert Fi.max() < len(Pi)
            it["vo"] = vo; it["vn"] = len(Pi); it["io"] = io
            it["tn"] = int(Fi.size) if index_is_count else int(len(Fi))
            if "bb" in it:
                it["bb"] = [np.round(Pi.min(0), 2).tolist(), np.round(Pi.max(0), 2).tolist()]
            newV.append(q.astype("<u2").reshape(-1))
            newI.append(Fi.astype("<u2").reshape(-1))
            vo += len(Pi); io += it["tn"]
            replaced.append(name)
        else:
            Pi = V[it["vo"]:it["vo"] + it["vn"]]
            nidx = it["tn"] if index_is_count else 3 * it["tn"]
            Fi = I[it["io"] if index_is_count else 3 * it["io"]: (it["io"] + nidx) if index_is_count else 3 * (it["io"] + it["tn"])].reshape(-1, 3)
            assert len(Fi) == 0 or Fi.max() < len(Pi)
            newV.append(Pi.astype("<u2").reshape(-1))
            newI.append(Fi.astype("<u2").reshape(-1))
            it["vo"] = vo; it["vn"] = len(Pi); it["io"] = io
            it["tn"] = int(Fi.size) if index_is_count else int(len(Fi))
            vo += len(Pi); io += it["tn"]
    return np.concatenate(newV), np.concatenate(newI), vo, io, replaced

def do_xg(src, dst):
    t = open(src).read()
    m = re.search(r'const ITEMS(?:: any\[\])? = (\[.*?\]);', t, flags=re.S)
    items = json.loads(m.group(1))
    # Check if there are any extra bolt items in xg (like tk_m3 / tk_m4)
    print(f"XG ({src.split('/')[-1]}) item ids:", [it["id"] for it in items])
    V = np.frombuffer(base64.b64decode(re.search(r'const V64 = "([^"]*)";', t).group(1)), dtype="<u2").reshape(-1, 3)
    I = np.frombuffer(base64.b64decode(re.search(r'const I64 = "([^"]*)";', t).group(1)), dtype="<u2")
    nv, ni, vo, io, rep = rebuild_buffers(items, V, I, "id", lambda p: np.clip(np.round(p / 0.02), 0, 65535), True)
    t = t[:m.start(1)] + json.dumps(items, separators=(",", ":")) + t[m.end(1):]
    t = re.sub(r'const V64 = "[^"]*";', lambda _: 'const V64 = "%s";' % base64.b64encode(nv.astype("<u2").tobytes()).decode(), t, count=1)
    t = re.sub(r'const I64 = "[^"]*";', lambda _: 'const I64 = "%s";' % base64.b64encode(ni.astype("<u2").tobytes()).decode(), t, count=1)
    t = t.replace("Rev 3.6e: nose ellipse profile carried back along the spine toward the rear flange",
                  "Rev 3.6g: seamless 3-sided nose arch, unstepped tapered arm, matched 08c + press-fit MK8 boss, lowered r3_10 (-14 mm) + 3rd M3 screw")
    open(dst, "w").write(t)
    print(f"Wrote {dst}: {len(t)} bytes ({len(t)/1e6:.2f} MB), replaced {len(rep)} items: {rep}")

def do_master(src, dst):
    Lns = open(src).read().split("\n")
    k = Lns[2].find('{"items"')
    pre = Lns[2][:k]
    end = Lns[2].rfind("}") + 1
    M = json.loads(Lns[2][k:end])
    tail = Lns[2][end:]
    V = np.frombuffer(base64.b64decode(Lns[3].split('"')[1]), dtype="<u2").reshape(-1, 3)
    I = np.frombuffer(base64.b64decode(Lns[4].split('"')[1]), dtype="<u2")
    def qfun(p):
        q = np.round((p + 130.0) * 100.0)
        assert q.min() >= 0 and q.max() <= 65535
        return q
    nv, ni, vo, io, rep = rebuild_buffers(M["items"], V, I, "n", qfun, False)
    M["nv"] = vo; M["nt"] = io
    assert M["wires"] == [], f"META.wires must stay empty, got {M['wires']}"
    Lns[2] = pre + json.dumps(M, separators=(",", ":")) + tail
    Lns[3] = Lns[3].split('"')[0] + '"' + base64.b64encode(nv.astype("<u2").tobytes()).decode() + '";'
    Lns[4] = Lns[4].split('"')[0] + '"' + base64.b64encode(ni.astype("<u2").tobytes()).decode() + '";'
    out = "\n".join(Lns)
    open(dst, "w").write(out)
    print(f"Wrote {dst}: {len(out)} bytes ({len(out)/1e6:.2f} MB), wires={M['wires']}, replaced {len(rep)} items: {rep}")

do_xg(R + "_rev36g/xg_live.tsx", R + "_rev36g/xg_rev36g.tsx")
do_xg(R + "wire_edm_rev35_x_gantry_viewer.html", R + "wire_edm_rev35_x_gantry_viewer.html")
do_master(R + "_rev36g/master_live.tsx", R + "_rev36g/master_rev36g.tsx")
