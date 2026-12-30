import sys, json, base64
sys.path.insert(0, 'project files')
import numpy as np, trimesh
import scene_rev3 as sc
from r3_lib import *
R = 'project files'
L = open(R + '_rev36d/master_live.tsx').read().split('\n')
k = L[2].find('{"items"')
pre = L[2][:k]
M = json.loads(L[2][k:L[2].rfind('}') + 1])
tail = L[2][k + len(json.dumps(M)):]  # not reliable; recompute
end = L[2].rfind('}') + 1
tail = L[2][end:]
V = np.frombuffer(base64.b64decode(L[3].split('"')[1]), dtype='<u2').reshape(-1, 3)
I = np.frombuffer(base64.b64decode(L[4].split('"')[1]), dtype='<u2')
S = sc.build('plate'); SS = sc.build('small')
XB = {'xb_screw0': 'cbscrew0', 'xb_screw1': 'cbscrew1', 'xb_nut0': 'cbnut0', 'xb_nut1': 'cbnut1'}
changed = ['utable', 'clamp0', 'clamp1', 'cscrew0', 'cscrew1', 'cnut0', 'cnut1', 'p08', 'p09', 'p10'] + list(XB)
newV = []; newI = []; vo = 0; io = 0
for it in M['items']:
    n = it['n']
    if n in changed:
        src = SS[XB[n]].man if n in XB else S[n].man
        t = to_tm(src); t.merge_vertices()
        P = np.asarray(t.vertices); F = np.asarray(t.faces)
        old = V[it['vo']:it['vo'] + it['vn']] / 100.0 - 130.0
        print(n, 'old bb', np.round(old.min(0), 2).tolist(), np.round(old.max(0), 2).tolist(), 'new bb', np.round(P.min(0), 2).tolist(), np.round(P.max(0), 2).tolist(), 'vn', len(P), 'tris', len(F))
    else:
        P = V[it['vo']:it['vo'] + it['vn']] / 100.0 - 130.0
        F = I[3 * it['io']:3 * (it['io'] + it['tn'])].reshape(-1, 3)
    q = np.round((P + 130.0) * 100.0)
    assert q.min() >= 0 and q.max() <= 65535
    assert F.max() < len(P)
    it['vo'] = vo; it['vn'] = len(P); it['io'] = io; it['tn'] = len(F)
    newV.append(q.astype('<u2').reshape(-1)); newI.append(F.astype('<u2').reshape(-1))
    vo += len(P); io += len(F)
M['nv'] = vo; M['nt'] = io
assert M['wires'] == []
L[2] = pre + json.dumps(M, separators=(',', ':')) + tail
L[3] = L[3].split('"')[0] + '"' + base64.b64encode(np.concatenate(newV).tobytes()).decode() + '";'
L[4] = L[4].split('"')[0] + '"' + base64.b64encode(np.concatenate(newI).tobytes()).decode() + '";'
out = '\n'.join(L)
open(R + '_rev36d/master_rev36d.tsx', 'w').write(out)
print('master bytes', len(out), 'tail', repr(tail), 'pre', repr(pre[-30:]))
