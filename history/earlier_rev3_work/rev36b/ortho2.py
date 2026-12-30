import sys; sys.path.insert(0,"project files")
exec(open('_rev36b/ortho.py').read().split('d = build_08d()')[0])
import scene_rev3 as sc
S = sc.build("plate")
d = build_08d(); c = build_08c()
fig, axs = plt.subplots(2,3, figsize=(21,13))
draw(axs[0,0], d, 'top', 'r3_08d top (nose)', xlim=(134,166), ylim=(177,208), grid=1)
draw(axs[0,1], d, 'side', 'r3_08d side nose', xlim=(177,200), ylim=(186,206), grid=1)
draw(axs[0,2], d+c, 'front', 'r3_08d+r3_08c front', xlim=(134,166), ylim=(94,204), grid=2)
draw(axs[1,0], c, 'top', 'r3_08c top', grid=1)
draw(axs[1,1], c, 'side', 'r3_08c side lower boss', xlim=(162,192), ylim=(94,104), grid=0.5)
# bottom view of boss: slice
draw(axs[1,2], c, 'front', 'r3_08c front lower', xlim=(138,162), ylim=(94,104), grid=0.5)
plt.tight_layout(); plt.savefig('_rev36b/before_close.png', dpi=110)
for n in ("ring_terminal","washer_m6","nut_m6","nozzle_power","pul_F3"):
    if n in S: print(n, np.round(S[n].bb,2).tolist())
