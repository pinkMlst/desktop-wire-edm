import sys, json, base64
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as sc
import cables_rev3 as cb
from r3_lib import *
S = sc.build("plate")
SS = sc.build("small")
XB = {"crossbar": "xb_crossbar", "cbscrew0": "xb_screw0", "cbscrew1": "xb_screw1", "cbnut0": "xb_nut0", "cbnut1": "xb_nut1", "blank": "xb_blank"}   # alt small-part setup, export only (own toggle group)
for k, nn in XB.items():
    it = SS[k]; it.ui = "XBAR"; S[nn] = it
GID = {"Frame": "frame", "Tank & Water": "tank", "Moving-X Wire C-Frame": "cframe", "Dual-Supported Y 3-Sided U-Table + Clamps": "utable", "Electronics Boxes": "elec", "Workpiece": "work", "Stationary Wire Supply": "supply", "Internal Electronics": "elec", "XBAR": "xbar"}
ENCL = {"p11", "p12", "p13", "p14", "p15a", "p15b"}
FRAME_X = set()
items = []; verts = []; idx = []; vo = 0; io = 0
for n, it in S.items():
    if n.startswith("_") or n == "wire_span": continue
    m = it.man.simplify(0.2) if it.kind != "wire" else it.man
    me = m.to_mesh(); V = np.asarray(me.vert_properties)[:, :3]; F = np.asarray(me.tri_verts)
    q = np.clip(np.round((V + 130.0) / 0.01), 0, 65535).astype(np.uint16)
    g = GID[it.ui]
    if n in ENCL: g = "encl"
    if n in FRAME_X: g = "frame"
    items.append(dict(n=n, g=g, mv=it.grp, c=it.color, k=it.kind, vo=vo, vn=len(V), io=io, tn=len(F)))
    verts.append(q.reshape(-1)); idx.append(F.astype(np.uint16).reshape(-1)); vo += len(V); io += len(F)
vb = np.concatenate(verts).astype("<u2").tobytes(); ib = np.concatenate(idx).astype("<u2").tobytes()
meta = dict(items=items, nv=int(vo), nt=int(io), yw=YW, ytn=YT_NOM, xc=XC, xmin=XW_MIN, xmax=XW_MAX, ymin=YT_MIN, ymax=YT_MAX, dcut=D_CUT, pe=PART_EDGE, ret=Y_RET, cables=cb.export_meta(), span=None, labels=[[t, round(p[0], 1), round(p[1], 1), round(p[2], 1), g, (h or ''), c] for (t, p, g, h, c) in S['_labels'] + __import__('elec_rev32').cable_labels()])
json.dump(dict(meta=meta, v=base64.b64encode(vb).decode(), i=base64.b64encode(ib).decode()), open("project files", "w"))
from collections import Counter
print("items", len(items), "verts", vo, "tris", io, "b64 KB", (len(vb) + len(ib)) * 4 // 3 // 1024)
print(Counter((i["g"], i["mv"]) for i in items))
bb = np.array([S[n].bb for n in S if not n.startswith("_")]); print("scene bbox", bb[:,0].min(0), bb[:,1].max(0))
