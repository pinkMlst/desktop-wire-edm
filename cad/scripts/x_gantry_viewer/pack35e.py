import pickle, json, base64, numpy as np, trimesh
M = pickle.load(open("project files", "rb"))
for tag in ["front", "rear"]:
    M["m8_" + tag] = trimesh.util.concatenate([M["bolt_" + tag], M["bolthead_" + tag]])
G = [
 ('p08',['p08'],'r3_08 moving C-frame carriage (saddle + hanger)','printed','#e8590c'),
 ('p08d',['p08d'],'r3_08d upper arm','printed','#f76707'),
 ('p08c',['p08c'],'r3_08c upper nozzle holder','printed','#ffa94d'),
 ('p09',['p09'],'r3_09 lower under-pass arm','printed','#d9480f'),
 ('p08e',['p08e'],'r3_08e X nut tower','printed','#c92a2a'),
 ('p08f',['p08f'],'r3_08f spool cradle','printed','#1971c2'),
 ('p09b',['p09b'],'r3_09b rear ABS return pulley','printed','#ae3ec9'),
 ('p09d_A',['p09d_A'],'r3_09d ceramic retainer flange (-X)','printed','#0ca678'),
 ('p09d_B',['p09d_B'],'r3_09d ceramic retainer flange (+X)','printed','#66a80f'),
 ('p10',['p10'],'r3_10 worm take-up bracket','printed','#e64980'),
 ('carX',['carX'],'MGN12H carriage block (X rail)','hardware','#2f9e44'),
 ('nutX',['nutX_flange','nutX_body','nutX_spring','nutX_preload'],'T8 (Tr8x2) brass anti-backlash nut, 4 pieces','hardware','#d9a441'),
 ('nboltsX',['nboltX0','nboltX1','nboltX2'],'3 x M3 x 10 nut flange bolts','hardware','#868e96'),
 ('dowels',['dowel0','dowel1'],'2 x 4.99 x 16 mm steel dowels','hardware','#adb5bd'),
 ('cscrews',['cscrew_f0','cscrew_f1'],'2 x M3 x 14 cradle screws (down into saddle)','hardware','#6c757d'),
 ('cties',['ctie_f0','ctie_f1'],'2 x M3 x 16 cradle tie screws (hanger front)','hardware','#495057'),
 ('mntbolts',['mnt_bolt0','mnt_bolt1','mnt_nut0','mnt_nut1'],'2 x M3 x 20 bolts + M3 nuts, r3_10 foot to r3_08 hanger','hardware','#343a40'),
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
    assert len(Vu) < 65535
    q = np.clip(np.round(Vu / Q), 0, 65535).astype("<u2")
    ids.append(Fu.astype("<u2").reshape(-1))
    items.append(dict(id=gid, label=label, grp=grp, c=col, vo=vo, vn=len(Vu), io=io, tn=len(Fu), bb=[np.round(Vu.min(0), 2).tolist(), np.round(Vu.max(0), 2).tolist()]))
    vs.append(q.reshape(-1)); vo += len(Vu); io += len(Fu)
vb = np.concatenate(vs).tobytes(); ib = np.concatenate(ids).tobytes()
json.dump(dict(items=items, q=Q, v=base64.b64encode(vb).decode(), i=base64.b64encode(ib).decode()), open("project files", "w"))
print("items", len(items), "verts", vo)
for it in items: print(it["id"], it["vn"], it["bb"])
