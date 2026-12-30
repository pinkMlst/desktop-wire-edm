import sys; sys.path.insert(0,"project files")
import trimesh, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import build_rev3 as B
m=trimesh.load("project files"); print("04 block overhang flags as stored:", B.check_overhangs(m))
parts=[("03x X mount",44,76,48,"#e8590c"),("03y Y mount",66.5,44,68,"#e8590c"),("04y rear block",34,62,53,"#1c7ed6"),("04 block (X)",34,36,42,"#1c7ed6"),("T-plate #1",60,60,5,"#2f9e44"),("T-plate #2",60,60,5,"#2f9e44")]
G=5.0; BED=300.0; M=5.0   # spacing between parts, margin from bed edge
x=M; y=M; rowh=0; pl=[]
# shelf pack, tallest first
for n,w,d,h,c in sorted(parts,key=lambda p:-p[2]):
    if x+w>BED-M: x=M; y+=rowh+G; rowh=0
    pl.append((n,x,y,w,d,h,c)); x+=w+G; rowh=max(rowh,d)
ymax=max(p[2]+p[4] for p in pl); xmax=max(p[1]+p[3] for p in pl)
print("layout (x0,y0,w,d) mm:"); [print("  ",p[0],p[1],p[2],p[3],p[4]) for p in pl]
print("used envelope %.1f x %.1f of %.0f x %.0f; part footprint %.0f mm2 of %.0f (%.1f%%)"%(xmax+M,ymax+M,BED,BED,sum(w*d for _,w,d,_,_ in [(0,)+p[3:6]+(0,) for p in pl][:0] or [])+sum(p[3]*p[4] for p in pl),BED*BED,100*sum(p[3]*p[4] for p in pl)/BED**2))
# overlap check with gap
ok=True
for i in range(len(pl)):
  for j in range(i+1,len(pl)):
    a,b=pl[i],pl[j]; gx=max(b[1]-(a[1]+a[3]),a[1]-(b[1]+b[3])); gy=max(b[2]-(a[2]+a[4]),a[2]-(b[2]+b[4])); 
    if max(gx,gy)<G-1e-6: ok=False
print("all gaps >= 5 mm:",ok, "tallest part", max(p[5] for p in pl),"mm")
fig,ax=plt.subplots(figsize=(8,8)); ax.add_patch(plt.Rectangle((0,0),BED,BED,fc="#f1f3f5",ec="k",lw=2))
for n,x0,y0,w,d,h,c in pl:
    ax.add_patch(plt.Rectangle((x0,y0),w,d,fc=c,ec="k",alpha=.85)); ax.text(x0+w/2,y0+d/2,"%s\n%.1f x %.1f x %.0f"%(n,w,d,h),ha="center",va="center",fontsize=7,color="w",fontweight="bold")
ax.set_xlim(-5,BED+5); ax.set_ylim(-5,BED+5); ax.set_aspect("equal"); ax.set_title("One 300 x 300 bed: 2 motor mounts + 2 end blocks + 2 T-plates (5 mm gaps)")
plt.savefig("project files",dpi=80)
