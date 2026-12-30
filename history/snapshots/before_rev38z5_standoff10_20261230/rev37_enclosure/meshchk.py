
import json, base64, numpy as np, trimesh
s=open('project files').read()
j=s[s.index('const MESH'):]; j=j[j.index('=')+1:]
M,_=json.JSONDecoder().raw_decode(j.strip())
def dec(d):
    q=np.frombuffer(base64.b64decode(d['v']),dtype='<u2').reshape(-1,3).astype(float)
    lo=np.array(d['lo']); hi=np.array(d['hi'])
    return lo + q/65535*(hi-lo)
V=dec(M['lid'])
print('lid decoded bounds', V.min(0).round(3), V.max(0).round(3), len(V))
old=trimesh.load('project files')
C=np.array([150.0, 362.2, 105.0])
print('old local', (old.vertices-C).min(0).round(3), (old.vertices-C).max(0).round(3))
E=M['lid_edges']
qi=np.frombuffer(base64.b64decode(E['i']),dtype='<u2')
print('edges idx count', qi.size, 'nv', len(dec(E)), 'keys', E.keys())
print('logic_pico', M['logic_pico'].keys(), M['logic_pico'].get('grp'), M['logic_pico'].get('c'))
# index dtype check
idx=np.frombuffer(base64.b64decode(M['lid']['i']),dtype='<u2'); print('lid idx', idx.size, idx.max())
