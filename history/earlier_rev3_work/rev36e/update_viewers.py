import json, re, base64, numpy as np, trimesh
R = 'project files'
view = trimesh.load(R + '_rev36e/p08d_view.stl', process=False)
Vu, inv = np.unique(np.round(view.vertices, 4), axis=0, return_inverse=True)
view = trimesh.Trimesh(Vu, inv.reshape(-1)[view.faces.reshape(-1)].reshape(-1, 3), process=False)
P = np.asarray(view.vertices); F = np.asarray(view.faces)
print('view', len(P), len(F), np.round(P.min(0),2), np.round(P.max(0),2))

def rebuild(items, V, I, key, qfun, index_is_count):
    newV=[]; newI=[]; vo=0; io=0
    order = sorted(range(len(items)), key=lambda i: items[i]['vo'])
    for i in order:
        it = items[i]
        name = it[key]
        if name == 'p08d':
            Pi, Fi = P, F
        else:
            Pi = V[it['vo']:it['vo']+it['vn']]
            nidx = it['tn'] if index_is_count else 3*it['tn']
            Fi = I[it['io'] if index_is_count else 3*it['io']: (it['io']+nidx) if index_is_count else 3*(it['io']+it['tn'])].reshape(-1,3)
            assert len(Fi)==0 or Fi.max() < len(Pi)
            newV.append(Pi.astype('<u2').reshape(-1)); newI.append(Fi.astype('<u2').reshape(-1))
            it['vo']=vo; it['vn']=len(Pi); it['io']=io; it['tn']= Fi.size if index_is_count else len(Fi)
            vo += len(Pi); io += Fi.size if index_is_count else len(Fi)
            continue
        q = qfun(Pi)
        assert Fi.max() < len(Pi)
        it['vo']=vo; it['vn']=len(Pi); it['io']=io; it['tn']= Fi.size if index_is_count else len(Fi)
        if 'bb' in it:
            it['bb'] = [np.round(Pi.min(0),2).tolist(), np.round(Pi.max(0),2).tolist()]
        newV.append(q.astype('<u2').reshape(-1)); newI.append(Fi.astype('<u2').reshape(-1))
        vo += len(Pi); io += Fi.size if index_is_count else len(Fi)
    return np.concatenate(newV), np.concatenate(newI), vo, io

def do_xg(src, dst, prefix):
    t = open(src).read()
    m = re.search(r'const ITEMS(?:: any\[\])? = (\[.*?\]);', t, flags=re.S)
    items = json.loads(m.group(1))
    V = np.frombuffer(base64.b64decode(re.search(r'const V64 = "([^"]*)";', t).group(1)), dtype='<u2').reshape(-1,3)
    I = np.frombuffer(base64.b64decode(re.search(r'const I64 = "([^"]*)";', t).group(1)), dtype='<u2')
    nv, ni, vo, io = rebuild(items, V, I, 'id', lambda p: np.clip(np.round(p/0.02),0,65535), True)
    t = t[:m.start(1)] + json.dumps(items, separators=(',', ':')) + t[m.end(1):]
    t = re.sub(r'const V64 = "[^"]*";', lambda _: 'const V64 = "%s";' % base64.b64encode(nv.astype('<u2').tobytes()).decode(), t, count=1)
    t = re.sub(r'const I64 = "[^"]*";', lambda _: 'const I64 = "%s";' % base64.b64encode(ni.astype('<u2').tobytes()).decode(), t, count=1)
    t = t.replace('Rev 3.6d rounded top: ellipsoidal nose flows into a rounded top spine back to the rear flange',
                  'Rev 3.6e: nose ellipse profile carried back along the spine toward the rear flange')
    open(dst,'w').write(t)
    print(dst, len(t), 'verts', vo, 'idx', io)

def do_master(src, dst):
    L = open(src).read().split('\n')
    k = L[2].find('{"items"')
    pre = L[2][:k]
    end = L[2].rfind('}') + 1
    M = json.loads(L[2][k:end])
    tail = L[2][end:]
    V = np.frombuffer(base64.b64decode(L[3].split('"')[1]), dtype='<u2').reshape(-1,3)
    I = np.frombuffer(base64.b64decode(L[4].split('"')[1]), dtype='<u2')
    def qfun(p):
        q = np.round((p + 130.0) * 100.0)
        assert q.min() >= 0 and q.max() <= 65535
        return q
    nv, ni, vo, io = rebuild(M['items'], V, I, 'n', qfun, False)
    M['nv'] = vo; M['nt'] = io
    assert M['wires'] == []
    L[2] = pre + json.dumps(M, separators=(',', ':')) + tail
    L[3] = L[3].split('"')[0] + '"' + base64.b64encode(nv.astype('<u2').tobytes()).decode() + '";'
    L[4] = L[4].split('"')[0] + '"' + base64.b64encode(ni.astype('<u2').tobytes()).decode() + '";'
    out = '\n'.join(L)
    open(dst,'w').write(out)
    print(dst, len(out), 'verts', vo, 'tris', io, 'wires', M['wires'])

do_xg(R+'_rev36e/xg_live.tsx', R+'_rev36e/xg_rev36e.tsx', 'xg')
do_xg(R+'wire_edm_rev35_x_gantry_viewer.html', R+'_rev36e/viewer_rev36e.html', 'html')
do_master(R+'_rev36e/master_live.tsx', R+'_rev36e/master_rev36e.tsx')
