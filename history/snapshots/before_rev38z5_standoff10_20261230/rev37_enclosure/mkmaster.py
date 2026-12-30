
import json, base64, sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import scene_rev3 as S
from r3_lib import to_tm

live = open('project files').read()
lines = live.split('\n')
jl = lines[2]
p0 = jl.index('{')
META = json.loads(jl[p0:].rstrip().rstrip(';'))
V = np.frombuffer(base64.b64decode(lines[3].split('"')[1]), dtype='<u2').reshape(-1, 3)
I = np.frombuffer(base64.b64decode(lines[4].split('"')[1]), dtype='<u2')
print('items', len(META['items']), 'V', len(V), 'I', len(I), 'nv', META['nv'], 'nt', META['nt'])

sc = S.build(variant='plate')
def mesh(key):
    tm = to_tm(sc[key].man)
    Vu, inv = np.unique(np.round(tm.vertices, 4), axis=0, return_inverse=True)
    F = inv.reshape(-1)[tm.faces.reshape(-1)].reshape(-1, 3)
    return Vu, F

# verify existing r3_17a unchanged matches page
Va, Fa = mesh('r3_17a')
it = [i for i in META['items'] if i['n'] == 'r3_17a'][0]
Pv = V[it['vo']:it['vo']+it['vn']]
qa = np.round((Va + 130) * 100).astype('<u2')
print('r3_17a same', len(qa) == len(Pv) and np.array_equal(np.sort(qa, axis=0), np.sort(Pv, axis=0)))

names = [i['n'] for i in META['items']]
bus = [k for k in sc if k.startswith('bus_')]
print('bus', bus, 'already in page', [b for b in bus if b in names])

newV = []; newI = []; vo = 0; io = 0
out_items = []
def emit(it, Pi, Fi):
    global vo, io
    it = dict(it)
    it['vo'] = vo; it['vn'] = len(Pi); it['io'] = io; it['tn'] = int(len(Fi))
    q = np.round((Pi + 130.0) * 100.0).astype('<u2')
    assert q.max() < 65535
    newV.append(q.reshape(-1)); newI.append(Fi.astype('<u2').reshape(-1))
    vo += len(Pi); io += int(len(Fi))
    out_items.append(it)

for it in META['items']:
    if it['n'] == 'r3_17b':
        Pi, Fi = mesh('r3_17b')
        emit(it, Pi, Fi)
        for b in bus:
            Pb, Fb = mesh(b)
            d = dict(it); d['n'] = b; d['g'] = 'encl'; d['k'] = 'hw'; d['c'] = sc[b].color
            emit(d, Pb, Fb)
        continue
    Pi = V[it['vo']:it['vo']+it['vn']]
    Fi = I[it['io']*3:(it['io'] + it['tn'])*3].reshape(-1, 3)
    # keep original quantized verts
    d = dict(it); d['vo'] = vo; d['vn'] = len(Pi); d['io'] = io
    newV.append(Pi.astype('<u2').reshape(-1)); newI.append(Fi.astype('<u2').reshape(-1))
    vo += len(Pi); io += int(len(Fi))
    out_items.append(d)

META['items'] = out_items
META['nv'] = vo
META['nt'] = io
META['wires'] = []
VV = np.concatenate(newV); II = np.concatenate(newI)
lines[2] = jl[:p0] + json.dumps(META, separators=(',', ':')) + (';' if jl.rstrip().endswith(';') else '')
lines[3] = 'const V64 = "' + base64.b64encode(VV.tobytes()).decode() + '";'
lines[4] = 'const I64 = "' + base64.b64encode(II.tobytes()).decode() + '";'
open('project files', 'w').write('\n'.join(lines))
print('new nv', vo, 'nt', io)
for it in out_items:
    if it['n'].startswith('r3_17') or it['n'].startswith('bus_'):
        print(it)
