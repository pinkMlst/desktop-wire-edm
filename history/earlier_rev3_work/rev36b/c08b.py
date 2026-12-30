import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/c08.py').read().split('hexp = reg')[0])
import scene_rev3 as sc
S=sc.build("plate")
hw=[(to_tm(S[n].man), col) for n,col in (("nozzle_power","#e6b800"),("ring_terminal","#444444"),("washer_m6","#bbbbbb"),("nut_m6","#888888")) if n in S]
cs=[('original',c0),('rx10 ry6',nose(c0,10,6)),('rx10 ry8',nose(c0,10,8)),('rx10 ry8 + rx12',nose(c0,10,8))]
fig=plt.figure(figsize=(24,12))
for i,(lab,c) in enumerate(cs):
    ax=fig.add_subplot(2,4,i+1,projection='3d'); iso(ax, [(c,'#2a9d8f')]+hw, (150,177,100), 30, -20, -115, lab+' boss below')
    ax=fig.add_subplot(2,4,4+i+1,projection='3d'); iso(ax, [(c,'#2a9d8f')]+hw, (150,177,100), 30, 30, -70, lab+' boss above')
plt.tight_layout(); plt.savefig('_rev36b/c08b.png', dpi=75)
