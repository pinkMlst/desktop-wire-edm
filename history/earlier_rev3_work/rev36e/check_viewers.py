import json, re, base64, numpy as np, trimesh
R='project files'

def load_xg(f):
    t=open(f).read()
    its=json.loads(re.search(r'const ITEMS(?:: any\[\])? = (\[.*?\]);', t, flags=re.S).group(1))
    I=np.frombuffer(base64.b64decode(re.search(r'const I64 = "([^"]*)";', t).group(1)), dtype='<u2')
    V=np.frombuffer(base64.b64decode(re.search(r'const V64 = "([^"]*)";', t).group(1)), dtype='<u2').reshape(-1,3)
    out={}
    run_i=run_v=0; bad=0
    for it in sorted(its, key=lambda i:i['vo']):
        if it['io']!=run_i or it['vo']!=run_v:
            print(' offset mismatch', it['id']); bad+=1
        run_i += it['tn']; run_v += it['vn']
        if it['tn']==0: continue
        F=I[it['io']:it['io']+it['tn']].reshape(-1,3)
        if F.max()>=it['vn']:
            print(' index overflow', it['id']); bad+=1
        q=V[it['vo']:it['vo']+it['vn']]*0.02
        out[it['id']]=(q,F)
    print(f, 'items', len(its), 'bad', bad, 'end', run_v, len(V), run_i, len(I))
    return out

def load_master(f):
    L=open(f).read().split('\n')
    k=L[2].find('{"items"')
    M=json.loads(L[2][k:L[2].rfind('}')+1])
    V=np.frombuffer(base64.b64decode(L[3].split('"')[1]), dtype='<u2').reshape(-1,3)
    I=np.frombuffer(base64.b64decode(L[4].split('"')[1]), dtype='<u2')
    out={}; run_i=run_v=0; bad=0
    for it in sorted(M['items'], key=lambda i:i['vo']):
        if it['io']!=run_i or it['vo']!=run_v:
            print(' offset mismatch', it['n']); bad+=1
        run_i += it['tn']; run_v += it['vn']
        F=I[3*it['io']:3*(it['io']+it['tn'])].reshape(-1,3)
        if len(F) and F.max()>=it['vn']:
            print(' index overflow', it['n']); bad+=1
        q=V[it['vo']:it['vo']+it['vn']]/100.0-130.0
        out[it['n']]=(q,F)
    print(f, 'items', len(M['items']), 'bad', bad, 'wires', M['wires'], 'nv', M['nv'], run_v, 'nt', M['nt'], run_i)
    return out

def cmp(a,b,label):
    changed=[]
    for k in a:
        if k not in b:
            changed.append((k,'missing')); continue
        qa,fa=a[k]; qb,fb=b[k]
        same = qa.shape==qb.shape and fa.shape==fb.shape and np.allclose(qa,qb,atol=0.011) and np.array_equal(fa,fb)
        if not same: changed.append(k)
    print(label, 'changed', changed)

x0=load_xg(R+'_rev36e/xg_live.tsx'); x1=load_xg(R+'_rev36e/xg_rev36e.tsx')
h0=load_xg(R+'wire_edm_rev35_x_gantry_viewer.html'); h1=load_xg(R+'_rev36e/viewer_rev36e.html')
m0=load_master(R+'_rev36e/master_live.tsx'); m1=load_master(R+'_rev36e/master_rev36e.tsx')
cmp(x0,x1,'xg'); cmp(h0,h1,'html'); cmp(m0,m1,'master')
for name,D in [('xg',x1),('html',h1),('master',m1)]:
    q,F=D['p08d']
    tm=trimesh.Trimesh(q,F,process=True)
    print(name,'p08d', len(q), len(F), 'bodies', tm.body_count, 'bb', np.round(tm.bounds,2).tolist(), 'vol', round(tm.volume,1))
