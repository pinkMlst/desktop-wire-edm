import sys, json, re, base64
sys.path.insert(0, 'project files')
import numpy as np, trimesh
import scene_rev3 as sc, build_rev3 as B
from r3_lib import *
R = 'project files'
S = sc.build('plate'); SS = sc.build('small')
XB = {'crossbar': 'xb_crossbar', 'cbscrew0': 'xb_screw0', 'cbscrew1': 'xb_screw1', 'cbnut0': 'xb_nut0', 'cbnut1': 'xb_nut1', 'blank': 'xb_blank'}
for k, nn in XB.items(): S[nn] = SS[k]

def tm_of(m):
    t = to_tm(m); t.merge_vertices(); return t
def combo(names):
    return trimesh.util.concatenate([tm_of(S[n].man) for n in names])
def load_items(f):
    t = open(f).read()
    its = json.loads(re.search(r'const ITEMS(?:: any\[\])? = (\[.*?\]);', t, flags=re.S).group(1))
    I = np.frombuffer(base64.b64decode(re.search(r'const I64 = "([^"]*)";', t).group(1)), dtype='<u2')
    V = np.frombuffer(base64.b64decode(re.search(r'const V64 = "([^"]*)";', t).group(1)), dtype='<u2').reshape(-1, 3)
    return t, {i['id']: i for i in its}, V, I
def old_mesh(D, id_):
    oi, oV, oI = D
    o = oi[id_]
    q = oV[o['vo']:o['vo'] + o['vn']] * 0.02
    F = oI[o['io']:o['io'] + o['tn']].reshape(-1, 3)
    assert F.max() < o['vn']
    return trimesh.Trimesh(q, F, process=False)

# new r3_10 mount hardware: 2 x M3x12 + 2 captive nuts
mnt = None
for zz in B.TK_MOUNT_Z_36D:
    xx = B.TK_MOUNT_X_36D
    b = tm_of(cyl_y(3.0, B.TK_FL_Y0, B.TK_FL_Y0 + 12.0, xx, zz) + cyl_y(5.5, B.TK_FL_Y0 - 3.0, B.TK_FL_Y0, xx, zz, 6))
    n = tm_of(B.hexprism_y(5.43, B.TK_SLOT_Y0_36D + 0.2, B.TK_SLOT_Y0_36D + 2.6, xx, zz) - cyl_y(2.5, 290, 300, xx, zz))
    mnt = b if mnt is None else trimesh.util.concatenate([mnt, b])
    mnt = trimesh.util.concatenate([mnt, n])

p08d_view = trimesh.load(R + '_rev36c/p08d_view.stl', process=False)
Vu, inv = np.unique(np.round(p08d_view.vertices, 4), axis=0, return_inverse=True)
p08d_view = trimesh.Trimesh(Vu, inv.reshape(-1)[p08d_view.faces.reshape(-1)].reshape(-1, 3), process=False)

def xg_meshes():
    _, oi, oV, oI = load_items(R + '_archive/xgantry_page_rev36_pre_rev36b.tsx')
    old = (oi, oV, oI)
    cur_t, ci, cV, cI = load_items(R + '_rev36d/xg_live.tsx')
    M = {}
    for id_ in ci:
        if id_ in ('p08', 'p09', 'p10'):
            M[id_] = tm_of(S[id_].man)
        elif id_ == 'p08d':
            M[id_] = p08d_view
        elif id_ == 'p08c':
            # master page holds the intact Rev 3.6b/c p08c display mesh; vertex order matches
            L = open(R + '_rev36d/master_live.tsx').read().split('\n')
            k = L[2].find('{"items"')
            META = {i['n']: i for i in json.loads(L[2][k:L[2].rfind('}') + 1])['items']}
            MV = np.frombuffer(base64.b64decode(L[3].split('"')[1]), dtype='<u2').reshape(-1, 3) / 100.0 - 130.0
            MI = np.frombuffer(base64.b64decode(L[4].split('"')[1]), dtype='<u2')
            m = META['p08c']
            q = MV[m['vo']:m['vo'] + m['vn']]
            F = MI[3 * m['io']:3 * (m['io'] + m['tn'])].reshape(-1, 3)
            xq = cV[ci['p08c']['vo']:ci['p08c']['vo'] + ci['p08c']['vn']] * 0.02
            assert np.abs(q - xq).max() < 0.011, np.abs(q - xq).max()
            M[id_] = trimesh.Trimesh(xq, F, process=False)
        elif id_ == 'mntbolts':
            M[id_] = mnt
        else:
            M[id_] = old_mesh(old, id_)
    return cur_t, ci, M

def html_meshes():
    cur_t, ci, cV, cI = load_items(R + 'wire_edm_rev35_x_gantry_viewer.html')
    _, oi, oV, oI = load_items(R + '_archive/xgantry_page_rev36_pre_rev36b.tsx')
    M = {}
    groups = {
        'nutX': ['nutX_flange', 'nutX_body', 'nutX_spring', 'nutX_preload'],
        'nboltsX': ['nboltX0', 'nboltX1', 'nboltX2'],
        'cties': ['ctie_f0', 'ctie_f1'],
        'ring': ['ring_terminal', 'washer_m6', 'nut_m6'],
        'm8_front': ['bolt_front', 'bolthead_front', 'nut_front'],
        'm8_rear': ['bolt_rear', 'bolthead_rear', 'nut_rear'],
        'bolt_F3': ['bolt_F3', 'nut_F3'],
        'wire_sup': ['wire_sup_carr'],
        'wire_ret': ['wire_return'],
    }
    for id_ in ci:
        if id_ == 'p08d':
            M[id_] = p08d_view
        elif id_ == 'mntbolts':
            M[id_] = mnt
        elif id_ == 'dowels':
            M[id_] = old_mesh((oi, oV, oI), 'dowels')
        elif id_ == 'cscrews':
            M[id_] = None   # removed in Rev 3.6 (vertical cradle screws deleted)
        elif id_ in groups:
            M[id_] = combo(groups[id_])
        elif id_ in S:
            m = S[id_].man
            if S[id_].kind != 'wire':
                m = m.simplify(0.2)
            M[id_] = tm_of(m)
        else:
            raise KeyError(id_)
    return cur_t, ci, M

def encode(items_order, M, Q=0.02):
    newV = []; newI = []; vo = 0; io = 0
    for it in items_order:
        t = M[it['id']]
        if t is None:
            it['vo'] = vo; it['vn'] = 0; it['io'] = io; it['tn'] = 0
            continue
        V = np.asarray(t.vertices); F = np.asarray(t.faces).reshape(-1)
        q = np.clip(np.round(V / Q), 0, 65535).astype('<u2')
        assert F.max() < 65535
        it['bb'] = [np.round(V.min(0), 2).tolist(), np.round(V.max(0), 2).tolist()]
        it['vo'] = vo; it['vn'] = len(q); it['io'] = io; it['tn'] = len(F)
        newV.append(q.reshape(-1)); newI.append(F.astype('<u2'))
        vo += len(q); io += len(F)
    return (base64.b64encode(np.concatenate(newV).astype('<u2').tobytes()).decode(),
            base64.b64encode(np.concatenate(newI).astype('<u2').tobytes()).decode())

def replace_buffers(text, items_json, v64, i64, prefix):
    lines = text.split('\n')
    li = [i for i, l in enumerate(lines) if l.startswith(prefix)][0]
    lines[li] = prefix + items_json + ';' + (' ' if False else '')
    out = '\n'.join(lines)
    out = re.sub(r'const V64 = "[^"]*";', lambda _: 'const V64 = "%s";' % v64, out, count=1)
    out = re.sub(r'const I64 = "[^"]*";', lambda _: 'const I64 = "%s";' % i64, out, count=1)
    return out

LABELS = {
    'p08': 'r3_08 moving C-frame carriage (Rev 3.6d: 2 side-entry 5.80 mm captive-nut slots at X 167, Z 144/182 for r3_10)',
    'p09': 'r3_09 lower under-pass arm (Rev 3.6d: dia 9 clearance scallop for the bottom-rear M4 gearbox bolt)',
    'p10': 'r3_10 worm take-up bracket (Rev 3.6d: right flange, 2 x M3x12 at Z 144/182, 38 mm vertical spread)',
    'mntbolts': '2 x M3 x 12 bolts + M3 captive nuts in 5.80 mm side-entry slots (r3_10 right flange to r3_08)',
}

# ---------- XG page ----------
t, ci, M = xg_meshes()
items = list(ci.values())
for it in items:
    if it['id'] in LABELS: it['label'] = LABELS[it['id']]
order = sorted(items, key=lambda i: i['vo'])
v64, i64 = encode(order, M)
out = replace_buffers(t, json.dumps(items, separators=(',', ':')), v64, i64, 'const ITEMS: any[] = ')
out = out.replace('Rev 3.6c', 'Rev 3.6d')
open(R + '_rev36d/xg_rev36d.tsx', 'w').write(out)
print('xg', len(out))

# ---------- HTML ----------
t, ci, M = html_meshes()
items = list(ci.values())
for it in items:
    if it['id'] in LABELS: it['label'] = LABELS[it['id']]
    if it['id'] == 'cscrews': it['label'] = 'Vertical cradle screws (removed in Rev 3.6)'
order = sorted(items, key=lambda i: i['vo'])
v64, i64 = encode(order, M)
out = replace_buffers(t, json.dumps(items, separators=(',', ':')), v64, i64, 'const ITEMS = ')
out = out.replace('Rev 3.6c', 'Rev 3.6d')
open(R + 'wire_edm_rev35_x_gantry_viewer.html', 'w').write(out)
print('html', len(out))
