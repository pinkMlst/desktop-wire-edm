#!project files
import json, math, collections
from pathlib import Path
import numpy as np
import trimesh, shapely
from shapely.geometry import Polygon, MultiPolygon, LineString, Point, box
from shapely.ops import unary_union
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.patches import Rectangle, Patch
from matplotlib.lines import Line2D

D = Path("project files")
L = json.loads((D / "layout.json").read_text())
G = D / "r38z6_enclosure_base_lid_x1_abs.gcode"
meshes = {n: trimesh.load(D / p["file"], force="mesh") for n, p in L["parts"].items()}

def polys(g):
    if g.is_empty: return []
    if g.geom_type == "Polygon": return [g]
    if hasattr(g, "geoms"):
        return [p for x in g.geoms for p in polys(x)]
    return []

def section(m, z):
    s = trimesh.intersections.mesh_plane(m, [0, 0, 1], [0, 0, z])
    if len(s) == 0: return Polygon()
    lines = [LineString(t[:, :2]) for t in s if np.linalg.norm(t[0,:2]-t[1,:2]) > 1e-8]
    faces = list(shapely.get_parts(shapely.polygonize(list(shapely.get_parts(unary_union(lines))))))
    # The mesh intersection points share vertices; rebuild material with even-odd containment.
    from shapely.ops import polygonize
    loops = m.section(plane_origin=[0,0,z], plane_normal=[0,0,1]).discrete
    result = Polygon()
    for loop in loops:
        if len(loop) < 4: continue
        p = Polygon(loop[:, :2])
        if not p.is_valid: p = shapely.make_valid(p)
        result = result.symmetric_difference(p)
    return unary_union(polys(result))

x=y=z=0.0
layer=0
typ="Custom"
width=.72
obj=-1
fan=0
segs=[]
end=False
filament=collections.defaultdict(float)
fans=collections.defaultdict(float)
types=collections.Counter()
for ln in G.open():
    if "; ===== end =====" in ln: end=True
    if ln.startswith(";LAYER_CHANGE"):
        layer+=1
    elif ln.startswith(";TYPE:"):
        typ=ln[6:].strip()
    elif ln.startswith(";WIDTH:"):
        width=float(ln[7:])
    elif ln.startswith("M486 S"):
        obj=int(ln.split()[1][1:])
    elif ln.startswith("M106"):
        vals=[t for t in ln.split(";")[0].split()[1:] if t.startswith("S")]
        fan=float(vals[0][1:]) if vals else 255
    elif ln.startswith("M107"):
        fan=0
    code=ln.split(";")[0].strip()
    if not code: continue
    ts=code.split()
    if ts[0] not in ("G0","G1","G2","G3"): continue
    p={t[0]:float(t[1:]) for t in ts[1:] if len(t)>1 and t[0] in "XYZEF"}
    nx,ny,nz=p.get("X",x),p.get("Y",y),p.get("Z",z)
    e=p.get("E",0)
    if e:
        key="start/end" if layer==0 or end else ({0:"base",1:"lid"}.get(obj,"other"))
        filament[key]+=e
    if e>0 and not end and (nx!=x or ny!=y or nz!=z):
        segs.append((layer,x,y,nx,ny,nz,typ,width,obj,e))
        types[typ]+=1
        if layer: 
            fans[(typ,round(fan/255*100,1))] += e
    x,y,z=nx,ny,nz

print("types",dict(types))
print("filament mm",dict(filament))
gm=math.pi*(1.75/2)**2*1.04/1000
print("filament g",{k:round(v*gm,2) for k,v in filament.items()})
print("fans",sorted([[k[0],k[1],round(v,2)] for k,v in fans.items()]))

def bounds(ss):
    a=np.array([[s[1],s[2]] for s in ss]+[[s[3],s[4]] for s in ss])
    return np.round([a.min(0),a.max(0)],3).tolist()

brim=[s for s in segs if s[6]=="Skirt/Brim"]
part=[s for s in segs if s[0]>0 and s[6] not in ("Skirt/Brim","Custom")]
purge=[s for s in segs if s[0]==0]
print("brim bounds",bounds(brim),"part bounds",bounds(part),"purge bounds",bounds(purge),"layers",layer,"max z",max(s[5] for s in part))

first={n:section(m,.14) for n,m in meshes.items()}
report={"support_segments":sum(v for k,v in types.items() if "support" in k.lower()),
        "brim_segments":len(brim)}
for n,fp in first.items():
    ps=polys(fp)
    outer=unary_union([Polygon(p.exterior) for p in ps])
    holes=unary_union([Polygon(r) for p in ps for r in p.interiors])
    print(n,"first layer components",len(ps),"area",round(fp.area,2),"holes",len(polys(holes)))
    inside_outer=0; inside_holes=0; bead_holes=0; bead_inner=0
    distances=[]
    own=[]
    for s in brim:
        line=LineString([(s[1],s[2]),(s[3],s[4])])
        mid=line.centroid
        nearest=min(first,key=lambda k:first[k].distance(mid))
        if nearest!=n: continue
        own.append(s)
        bead=line.buffer(s[7]/2,cap_style=2)
        if line.intersection(outer).length>.001: inside_outer+=1
        if not holes.is_empty:
            if line.intersection(holes).length>.001: inside_holes+=1
            if bead.intersection(holes).area>.001: bead_holes+=1
        if bead.intersection(outer).area>.05: bead_inner+=1
        distances.append(max(outer.distance(Point(s[1],s[2])),outer.distance(Point(s[3],s[4]))))
    print(n,"brim",len(own),"inside outer",inside_outer,"inside holes",inside_holes,
          "bead holes",bead_holes,"bead inner >.05",bead_inner,"max distance",round(max(distances),3),
          "bounds",bounds(own))
    report[n]=dict(brim_segments=len(own),brim_inside_outer_outline=inside_outer,
                   brim_inside_holes=inside_holes,brim_beads_intersecting_holes=bead_holes,
                   brim_max_distance=round(max(distances),3),brim_bounds=bounds(own),
                   first_layer_holes=len(polys(holes)))

# Check every layer's brim against that layer is unnecessary because brim should only exist on layer 1.
print("brim layers",sorted(set(s[0] for s in brim)))

# Build extrusion geometry per selected layer to verify holes remain open.
from collections import defaultdict
by_layer=defaultdict(list)
z_layer={}
for s in segs:
    if s[0]>0:
        by_layer[s[0]].append(s)
        z_layer[s[0]]=max(z_layer.get(s[0],0),s[5])

def extruded(ss):
    ls=[LineString([(s[1],s[2]),(s[3],s[4])]) for s in ss if abs(s[1]-s[3])+abs(s[2]-s[4])>0]
    ws=[s[7]/2 for s in ss if abs(s[1]-s[3])+abs(s[2]-s[4])>0]
    return unary_union(shapely.buffer(np.array(ls,dtype=object),np.array(ws),quad_segs=4))

hole_results=[]
# Check first layer and representative upper layers where vertical pilots and lid holes are present.
check_layers=sorted(set([1]+[min(z_layer,key=lambda k:abs(z_layer[k]-zz)) for zz in [2.0,4.0,6.0,8.0,10.0,12.0,20.0,34.0,36.0,38.0,40.0,42.0,44.0]]))
for k in check_layers:
    zz=z_layer[k]
    mid=.14 if k==1 else (z_layer[k]+z_layer[k-1])/2
    ss=by_layer[k]
    ext=extruded(ss)
    for n,m in meshes.items():
        if mid>m.bounds[1,2]: continue
        fp=first[n] if k==1 else section(m,mid)
        for p in polys(fp):
            for ring in p.interiors:
                h=Polygon(ring)
                b=h.bounds
                dx,dy=b[2]-b[0],b[3]-b[1]
                if 2.2<dx<4.0 and 2.2<dy<4.0:
                    overlap=ext.intersection(h).area
                    c=h.centroid
                    # Distance from center to nearest extrusion centerline, less half width.
                    near=[s for s in ss if min(s[1],s[3])-2<c.x<max(s[1],s[3])+2 and min(s[2],s[4])-2<c.y<max(s[2],s[4])+2]
                    clear=min([LineString([(s[1],s[2]),(s[3],s[4])]).distance(c)-s[7]/2 for s in near],default=99)
                    # Check centerlines against hole, which is the geometric test independent of nominal bead overlap.
                    inner=h.buffer(-.05)
                    crossing=sum(1 for s in near if LineString([(s[1],s[2]),(s[3],s[4])]).intersection(inner).length>.001)
                    hole_results.append(dict(layer=k,z=zz,part=n,center=[round(c.x,3),round(c.y,3)],
                        model_size=[round(dx,3),round(dy,3)],clear_diameter=round(2*clear,3),
                        overlap_area=round(overlap,4),centerline_crossings=crossing))
print("hole checks",len(hole_results))
groups=defaultdict(list)
for h in hole_results: groups[(h["part"],h["layer"],h["z"])].append(h)
for k,hs in groups.items():
 print(k,"count",len(hs),"model",min(h["model_size"][0] for h in hs),max(h["model_size"][0] for h in hs),
 "clear",min(h["clear_diameter"] for h in hs),max(h["clear_diameter"] for h in hs),
 "crossings",sum(h["centerline_crossings"] for h in hs),"max overlap",max(h["overlap_area"] for h in hs))

report.update(holes=hole_results,filament_mm=dict(filament),part_bounds=bounds(part),brim_bounds=bounds(brim))
(D/"verification.json").write_text(json.dumps(report,indent=2))

fig,ax=plt.subplots(figsize=(12,12.5))
ax.add_patch(Rectangle((0,0),300,300,facecolor="#f5f5f2",edgecolor="#333333",lw=1.5))
ax.add_patch(Rectangle((20,20),250,265,fill=False,edgecolor="#777777",ls="--",lw=1))
tokens=L["g29"].split()[1:]
pv={t[0]:float(t[1:]) for t in tokens}
ax.add_patch(Rectangle((pv["L"],pv["F"]),pv["R"]-pv["L"],pv["B"]-pv["F"],fill=False,edgecolor="#8e44ad",ls="-.",lw=1.3))

colors={"base":"#2878b5","lid":"#2a9d8f"}
for n,m in meshes.items():
 b=m.bounds
 ax.add_patch(Rectangle((b[0,0],b[0,1]),m.extents[0],m.extents[1],facecolor="white",edgecolor="#555555",lw=.6,zorder=1))
 fp=first[n]
 for p in polys(fp):
  from matplotlib.path import Path as MP
  from matplotlib.patches import PathPatch
  verts=[];codes=[]
  for ring in [p.exterior,*p.interiors]:
   cs=list(ring.coords)
   verts += cs
   codes += [MP.MOVETO]+[MP.LINETO]*(len(cs)-2)+[MP.CLOSEPOLY]
  ax.add_patch(PathPatch(MP(verts,codes),facecolor="#e4edf2" if n=="base" else "#e3f2ee",edgecolor="none",zorder=1))

def draw(ss,color,lw,alpha=1,zorder=2):
 ax.add_collection(LineCollection([[[s[1],s[2]],[s[3],s[4]]] for s in ss],colors=color,linewidths=lw,alpha=alpha,zorder=zorder,capstyle="round"))
draw(brim,"#e69500",.65,zorder=2)
# Upper boundary walls show internal layout.
upper=[s for s in segs if s[6] in ("External perimeter","Overhang perimeter") and (s[0] in check_layers or s[0]%15==0)]
draw(upper,"#999999",.45,.65,zorder=2)
for i,n in enumerate(meshes):
 ss=[s for s in by_layer[1] if s[6]!="Skirt/Brim" and (s[8]==i or (s[8]<0 and ((s[2]<150)==(n=="base"))))]
 draw(ss,colors[n],.45,.9,zorder=3)
draw(purge,"#d62728",2.4,zorder=4)

def hdim(x1,x2,y,text):
 ax.annotate("",xy=(x1,y),xytext=(x2,y),arrowprops=dict(arrowstyle="<->",lw=.9,color="black"),zorder=6)
 ax.text((x1+x2)/2,y+1.3,text,ha="center",va="bottom",fontsize=10,zorder=7,bbox=dict(facecolor="white",edgecolor="none",alpha=.85,pad=.5))
def vdim(y1,y2,x,text):
 ax.annotate("",xy=(x,y1),xytext=(x,y2),arrowprops=dict(arrowstyle="<->",lw=.9,color="black"),zorder=6)
 ax.text(x+1.5,(y1+y2)/2,text,ha="left",va="center",rotation=90,fontsize=10,zorder=7,bbox=dict(facecolor="white",edgecolor="none",alpha=.85,pad=.5))

for n,m in meshes.items():
 b=m.bounds;c=(b[0]+b[1])/2
 title=("BASE" if n=="base" else "LID")+" x 1"
 orient="back plate on bed" if n=="base" else "outer face on bed"
 ax.text(c[0],c[1],f"{title}\n{m.extents[0]:.2f} x {m.extents[1]:.2f} mm\nheight {m.extents[2]:.2f} mm, {orient}\nX {b[0,0]:.2f} to {b[1,0]:.2f}\nY {b[0,1]:.2f} to {b[1,1]:.2f}",
 ha="center",va="center",fontsize=10.5,zorder=8,bbox=dict(boxstyle="round,pad=.4",facecolor="white",edgecolor=colors[n],alpha=.94))
 vdim(b[0,1],b[1,1],263,f"{m.extents[1]:.2f} mm")

bb=meshes["base"].bounds; lb=meshes["lid"].bounds
hdim(bb[0,0],bb[1,0],32,f"{meshes['base'].extents[0]:.2f} mm")
ax.plot([bb[0,0]]*2,[31,bb[0,1]-8],color="#555",lw=.6)
ax.plot([bb[1,0]]*2,[31,bb[0,1]-8],color="#555",lw=.6)
vdim(bb[1,1],lb[0,1],263,f"{lb[0,1]-bb[1,1]:.2f}")
ax.text(108,(bb[1,1]+lb[0,1])/2,"22 mm between parts",ha="center",va="center",fontsize=9,rotation=0,visible=False)
ax.text(150,291.5,"Purge: X60 to X240, Y288 and Y287.2",ha="center",va="bottom",fontsize=9,color="#b22222")
ax.plot(10,10,marker="+",color="black",ms=10,mew=1.5)
ax.text(13,10,"End park X10 Y10",fontsize=8,va="center")
ax.text(150,306,"DOOR SIDE (front, high Y)",ha="center",va="bottom",fontsize=10,weight="bold")
ax.text(150,-12,"CAMERA SIDE (back, low Y)",ha="center",va="top",fontsize=10,weight="bold")
ax.set_xlim(-4,304);ax.set_ylim(-19,313)
ax.set_aspect("equal");ax.set_xticks(range(0,301,20));ax.set_yticks(range(0,301,20))
ax.set_xlabel("X (mm)");ax.set_ylabel("Y (mm)")
ax.grid(True,color="#dddddd",lw=.5,zorder=0)
ax.set_title("Top view: FT-5 plate, Rev 3.8z6 enclosure\nABS, 30% gyroid, 8 mm outer-only brim, no supports, XY x1.006",fontsize=14,pad=12)
handles=[
 Line2D([0],[0],color=colors["base"],lw=3,label="Base first layer"),
 Line2D([0],[0],color=colors["lid"],lw=3,label="Lid first layer"),
 Line2D([0],[0],color="#e69500",lw=3,label="8 mm outer brim"),
 Line2D([0],[0],color="#d62728",lw=3,label="Purge line"),
 Line2D([0],[0],color="#8e44ad",ls="-.",lw=1.3,label=L["g29"]),
 Line2D([0],[0],color="#777777",ls="--",lw=1,label="Allowed area X20-270, Y20-285")]
ax.legend(handles=handles,loc="upper center",bbox_to_anchor=(.5,-.065),ncol=3,fontsize=9,frameon=False)
fig.tight_layout()
fig.savefig(D/"r38z6_enclosure_plate_preview.png",dpi=150)
print("saved preview")
