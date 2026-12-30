import json, re, base64, numpy as np, trimesh, sys
sys.path.insert(0, 'project files')
import scene_rev3 as sc
from r3_lib import *
S = sc.build('plate')
for f in ('_rev36d/xg_rev36d.tsx', 'wire_edm_rev35_x_gantry_viewer.html'):
    t = open(f).read()
    its = json.loads(re.search(r'const ITEMS(?:: any\[\])? = (\[.*?\]);', t, flags=re.S).group(1))
    I = np.frombuffer(base64.b64decode(re.search(r'const I64 = "([^"]*)";', t).group(1)), dtype='<u2')
    V = np.frombuffer(base64.b64decode(re.search(r'const V64 = "([^"]*)";', t).group(1)), dtype='<u2').reshape(-1, 3)
    print('==', f, 'items', len(its), 'I', len(I), 'sum tn', sum(i['tn'] for i in its), 'V', len(V), 'sum vn', sum(i['vn'] for i in its))
    run_i = 0; run_v = 0; bad = 0
    for it in sorted(its, key=lambda i: i['vo']):
        if it['io'] != run_i or it['vo'] != run_v: print('   offset mismatch', it['id']); bad += 1
        run_i += it['tn']; run_v += it['vn']
        if it['tn'] == 0: print('   empty', it['id']); continue
        F = I[it['io']:it['io'] + it['tn']].reshape(-1, 3)
        q = V[it['vo']:it['vo'] + it['vn']] * 0.02
        if F.max() >= it['vn']: print('   index overflow', it['id']); bad += 1; continue
        tm = trimesh.Trimesh(q, F, process=True)
        flag = ''
        if it['id'] in ('p08', 'p09', 'p10', 'p08c', 'p08d', 'mntbolts'):
            flag = ' <== '
        print('  ', it['id'], 'vn', it['vn'], 'tris', len(F), 'bodies', tm.body_count, 'vol', round(tm.volume), 'bb', np.round(tm.bounds, 1).tolist(), flag)
    print('   bad', bad)
