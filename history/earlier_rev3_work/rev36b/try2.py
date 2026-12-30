import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
from nose import *
exec(open('project files').read().split('d = build_08d()')[0])
d0=build_08d()
def dome(m, zc, rz, ry, rx=12.0):
    yc = 179.5 + ry
    ell = ellipsoid((XC, yc, zc), (rx, ry, rz))
    back = box(100.0, 200.0, yc, 320.0, 150.0, 260.0)
    return m ^ (ell + back)
cands = [(192,12,7.59),(193,13,13.01),(194,12,13.66),(192,12,9.0),(193,13,10.0),(191,11,7.0)]
fig, axs = plt.subplots(len(cands),3, figsize=(18,5*len(cands)))
for i,(zc,rz,ry) in enumerate(cands):
    d = dome(d0, zc, rz, ry)
    print(zc,rz,ry, "vol", round(d.volume(),1), "removed", round(d0.volume()-d.volume(),1), "added", (d-d0).volume(), "ymin", round(to_tm(d).bounds[0][1],2))
    draw(axs[i,0], d, 'top', f'top zc{zc} rz{rz} ry{ry}', xlim=(134,166), ylim=(177,208), grid=1)
    draw(axs[i,1], d, 'side', 'side', xlim=(177,200), ylim=(186,208), grid=1)
    draw(axs[i,2], d, 'front', 'front', xlim=(134,166), ylim=(186,206), grid=1)
plt.tight_layout(); plt.savefig('_rev36b/try2.png', dpi=80)
