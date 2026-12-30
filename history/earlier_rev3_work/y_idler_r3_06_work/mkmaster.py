import json, base64, sys
sys.path.insert(0, "project files")
import numpy as np
import scene_rev3 as S
from r3_lib import to_tm
lines = open('project files').read().split('\n')
jl = lines[2]; p0 = jl.index('{')
META = json.loads(jl[p0:].rstrip().rstrip(';'))
V = np.frombuffer(base64.b64decode(lines[3].split('"')[1]), dtype='<u2').reshape(-1, 3)
I = np.frombuffer(base64.b64decode(lines[4].split('"')[1]), dtype='<u2')
sc = S.build(variant='plate')
def mesh(key):
    tm = to_tm(sc[key].man)
    Vu, inv = np.unique(np.round(tm.vertices, 4), axis=0, return_inverse=True)
    F = inv.reshape(-1)[tm.faces.reshape(-1)].reshape(-1, 3)
    return Vu, F
def page_pts(it):
    return V[it['vo']:it['vo']+it['vn']].astype(float) / 100.0 - 130.0
it = [i for i in META['items'] if i['n'] == 'bar_L'][0]
Pb, _ = mesh('bar_L')
print('bar_L match', np.allclose(np.sort(page_pts(it), axis=0), np.sort(Pb, axis=0), atol=0.011))
it5 = [i for i in META['items'] if i['n'] == 'p05'][0]
print('page p05 bounds before', page_pts(it5).min(0).round(2), page_pts(it5).max(0).round(2))
UPD = ['p05']
newV = []; newI = []; vo = 0; io = 0; out = []
for it in META['items']:
    d = dict(it)
    if it['n'] in UPD:
        Pi, Fi = mesh(it['n'])
        q = np.round((Pi + 130.0) * 100.0).astype('<u2')
        assert q.max() < 65535 and len(Pi) < 65535
        Fi = Fi.astype('<u2')
        print('update', it['n'], 'vn', it['vn'], '->', len(Pi), 'bounds', Pi.min(0).round(2), Pi.max(0).round(2))
    else:
        q = V[it['vo']:it['vo']+it['vn']]
        Fi = I[it['io']*3:(it['io'] + it['tn'])*3].reshape(-1, 3)
    d['vo'] = vo; d['vn'] = len(q); d['io'] = io; d['tn'] = int(len(Fi))
    newV.append(np.asarray(q, dtype='<u2').reshape(-1)); newI.append(np.asarray(Fi, dtype='<u2').reshape(-1))
    vo += len(q); io += int(len(Fi))
    out.append(d)
META['items'] = out; META['nv'] = vo; META['nt'] = io
VV = np.concatenate(newV); II = np.concatenate(newI)
lines[2] = jl[:p0] + json.dumps(META, separators=(',', ':')) + (';' if jl.rstrip().endswith(';') else '')
lines[3] = 'const V64 = "' + base64.b64encode(VV.tobytes()).decode() + '";'
lines[4] = 'const I64 = "' + base64.b64encode(II.tobytes()).decode() + '";'
open('project files', 'w').write('\n'.join(lines))
print('new nv', vo, 'nt', io)
