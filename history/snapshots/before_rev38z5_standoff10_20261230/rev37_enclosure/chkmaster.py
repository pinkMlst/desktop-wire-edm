
import json, base64, numpy as np, trimesh
s = open('project files').read()
lines = s.split('\n')
jl = lines[2]; META = json.loads(jl[jl.index('{'):].rstrip().rstrip(';'))
V = np.frombuffer(base64.b64decode(lines[3].split('"')[1]), dtype='<u2').reshape(-1, 3)
I = np.frombuffer(base64.b64decode(lines[4].split('"')[1]), dtype='<u2')
print(len(V), len(I)//3, META['nv'], META['nt'], 'wires', META['wires'])
vo = io = 0
bad = 0
for it in META['items']:
    if it['vo'] != vo or it['io'] != io: bad += 1
    f = I[it['io']*3:(it['io']+it['tn'])*3]
    if len(f) and f.max() >= it['vn']: bad += 1; print('idx overflow', it['n'])
    vo += it['vn']; io += it['tn']
print('offset errors', bad, 'end', vo, io)
lid = trimesh.load('project files')
for it in META['items']:
    if it['n'] in ('r3_17b', 'bus_bolt_12v', 'bus_rings_gnd'):
        v = V[it['vo']:it['vo']+it['vn']] / 100.0 - 130
        print(it['n'], v.min(0).round(2), v.max(0).round(2))
print('stl lid', lid.bounds.round(2).tolist())
print('items', len(META['items']))
