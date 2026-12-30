#!project files
import json, collections
from pathlib import Path
import numpy as np
import trimesh
from shapely.geometry import LineString, box, MultiLineString, Point
from shapely.ops import unary_union

D=Path(__file__).resolve().parent
L=json.loads((D/"layout.json").read_text())
b=L["parts"]["base"]["bounds"]
S=1.006
def px(x): return b[0][0]+(x-60)*S
def py(z): return b[1][1]-(z-62)*S
ports={
 "Pico micro-USB":dict(x0=74.5,x1=86.5,floor=363.15-340,wall="assembly +Z wall (low print Y)",ya=py(149),yb=py(144.7)),
 "Uno USB-B":dict(x0=207.1,x1=227.1,floor=353.0-340,wall="assembly -Z wall (high print Y)",ya=py(65.3),yb=py(61)),
}
layers=collections.defaultdict(list)
zs={}
x=y=z=0.
layer=0;typ="";width=.65;obj=-1
for ln in (D/"r38z6_enclosure_base_lid_x1_abs.gcode").open():
 if ln.startswith(";LAYER_CHANGE"):layer+=1
 elif ln.startswith(";Z:"):zs[layer]=float(ln[3:])
 elif ln.startswith(";TYPE:"):typ=ln[6:].strip()
 elif ln.startswith(";WIDTH:"):width=float(ln[7:])
 code=ln.split(";")[0].split()
 if not code or code[0] not in ("G0","G1","G2","G3"):continue
 p={t[0]:float(t[1:]) for t in code[1:] if len(t)>1 and t[0] in "XYZEF"}
 nx,ny,nz=p.get("X",x),p.get("Y",y),p.get("Z",z)
 if layer and p.get("E",0)>0 and (nx!=x or ny!=y):
  if min(y,ny)<140.5:
   layers[layer].append((x,y,nx,ny,width))
 x,y,z=nx,ny,nz

m=trimesh.load(D.parent/"r3_17a_unified_enclosure_base_x1.stl")
out={}
for name,p in ports.items():
 x0,x1=px(p["x0"]),px(p["x1"])
 ya,yb=p["ya"],p["yb"]
 # Inset 0.45 mm from nominal side edges to allow for the extrusion bead ending at the edge.
 region=box(x0+.45,ya,x1-.45,yb)
 obstruct=[]
 checked=[]
 below=[]
 widths=[]
 for k in sorted(zs):
  mid=zs[k]-.1
  ss=layers[k]
  hits=0
  crossing=0
  blocked_probes=0
  wallseg=[]
  for a in ss:
   if max(a[1],a[3])<ya-1 or min(a[1],a[3])>yb+1:continue
   line=LineString([(a[0],a[1]),(a[2],a[3])])
   wallseg.append((line,a[4]))
  if mid>p["floor"]+.2:
   for line,w in wallseg:
    if line.intersects(region):crossing+=1
    if line.buffer(w/2).intersection(box(x0+.1,ya,x1-.1,yb)).area>.01:hits+=1
   # Probe straight passages from outside to inside at several X positions.
   for f in np.linspace(.08,.92,11):
    xx=x0+(x1-x0)*f
    probe=LineString([(xx,ya),(xx,yb)])
    if any(line.distance(probe)<w/2 for line,w in wallseg):
     blocked_probes+=1
   checked.append(k)
   if crossing or hits or blocked_probes:
    obstruct.append(dict(layer=k,z=zs[k],crossing=crossing,bead_hits=hits,blocked_probes=blocked_probes))
   # Measure the actual gap along the middle of the wall.
   ym=(ya+yb)/2
   scan=LineString([(x0-8,ym),(x1+8,ym)])
   material=unary_union([line.buffer(w/2).intersection(scan) for line,w in wallseg if line.distance(scan)<=w/2])
   gaps=scan.difference(material)
   center=Point((x0+x1)/2,ym)
   cs=[]
   parts=[gaps] if gaps.geom_type=="LineString" else list(getattr(gaps,"geoms",[]))
   for g in parts:
    if g.distance(center)<.01:cs.append(g.bounds)
   if cs:widths.append([zs[k],round(cs[0][0],3),round(cs[0][2],3)])
  elif p["floor"]-.5<mid<p["floor"]:
   probe=LineString([((x0+x1)/2,ya),((x0+x1)/2,yb)])
   below.append(dict(z=zs[k],center_wall_present=any(line.distance(probe)<w/2 for line,w in wallseg)))
 # Independent model check against source mesh.
 origins=[];directions=[]
 for xx in np.linspace(p["x0"]+.5,p["x1"]-.5,7):
  for zz in [p["floor"]+340+.5,(p["floor"]+340+385.4)/2,385.0]:
   origins.append([xx,zz,140 if "Pico" in name else 70])
   directions.append([0,0,1 if "Pico" in name else -1])
 hits=m.ray.intersects_location(np.array(origins,float),np.array(directions,float),multiple_hits=True)
 out[name]=dict(assembly_x=[p["x0"],p["x1"]],assembly_y=[p["floor"]+340,385.4],
  print_x=[round(x0,3),round(x1,3)],print_x_center=round((x0+x1)/2,3),
  wall=p["wall"],wall_print_y=[52.484,round(py(145.2),3)] if "Pico" in name else [round(py(64.8),3),139.0],
  floor_print_z=round(p["floor"],3),top_print_z=45.4,
  checked_layers=len(checked),first_checked_z=zs[checked[0]],last_checked_z=zs[checked[-1]],
  obstructed_layers=obstruct,below_floor=below,
  measured_gap_at_selected_layers=[widths[i] for i in sorted(set([0,len(widths)//2,len(widths)-1]))] if widths else [],
  model_ray_hits=len(hits[0]))
print(json.dumps(out,indent=2))
(D/"usb_verification.json").write_text(json.dumps(out,indent=2))
v=D/"verification.json"
data=json.loads(v.read_text());data["usb_openings"]=out;v.write_text(json.dumps(data,indent=2))
