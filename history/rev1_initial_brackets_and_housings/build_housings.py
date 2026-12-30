
import math, numpy as np, trimesh
from manifold3d import Manifold, CrossSection
OUT="project files"
FLOOR=2.4; WALL=2.8; CX, CY = 72.0, 52.0
OX, OY = CX/2+WALL, CY/2+WALL            # 38.8, 28.8
LUGX, LUGY = OX+2.0, OY+2.0              # 40.8, 30.8
SO_H=8.0; BT=1.6
TH=48.0  # channel/louver slope, deg from horizontal (>=45 => support free)

def box(x0,x1,y0,y1,z0,z1):
    return Manifold.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
def cyl(cx,cy,z0,z1,r,seg=48):
    return Manifold.cylinder(z1-z0,r,r,seg).translate((cx,cy,z0))
def union(L):
    return Manifold.batch_boolean(L, 0) if False else sum(L[1:], L[0])
def rotz(m,a): return m.rotate((0,0,a))

def exit_parts(wx, n, H):
    """Exit assembly in local frame: exit wall at x=-wx (wall outer face), wall inner at -(wx-WALL)."""
    pitch=12.5; ys=[(i-(n-1)/2)*pitch for i in range(n)]
    B=(n-1)/2*pitch+5.75+3.0          # boss half width
    bossH=28.0; bt=8.0; gap=5.5; pt=3.0; ph=15.0
    boss=box(-wx-bt,-wx+1.0,-B,B,0,bossH)
    cuts=[]
    xin=-(wx-WALL); zin=22.0
    for y in ys:
        c=Manifold.cube((30,4.5,4.5),True)
        c=c.translate((15-3,0,0))                       # starts 3 mm behind P_in along its axis
        c=c.rotate((0,180-TH,0)).translate((xin,y,zin))
        cuts.append(c)
    # plate + side ribs (added after cuts)
    xf=-wx-bt
    plate=box(xf-gap-pt,xf-gap,-B,B,0,ph)
    for y in ys:
        for s in (-1,1):
            plate=plate-box(xf-gap-pt-1,xf-gap+1,y+s*3.75-2.0,y+s*3.75+2.0,2.5,4.5)  # 4.0 x 2.0 zip-tie slots
    ribs=[box(xf-gap-pt,xf+0.5,s*(B-3.0)-(0 if s>0 else 0) if False else (B-3.0 if s>0 else -B),(B if s>0 else -B+3.0),0,ph) for s in (-1,1)]
    return boss,cuts,[plate]+ribs,B

def ears(sign_dir):
    # ears on local -y side, 40 mm pitch, hole 10 mm from wall, bottom at z=0
    L=[]; holes=[]
    for x in (-20.0,20.0):
        hy=-(OY+10.0)
        L.append(box(x-7,x+7,hy,-OY+1.0,0,5.0)); L.append(cyl(x,hy,0,5.0,7.0))
        holes.append(cyl(x,hy,-1,6,1.7))
    return L,holes

def base(kind):
    Hin = 42.0 if kind=="power" else 28.0
    H=FLOOR+Hin
    parts=[box(-OX,OX,-OY,OY,0,H)]
    for sx in (-1,1):
        for sy in (-1,1): parts.append(cyl(sx*LUGX,sy*LUGY,0,H,4.0))
    m=union(parts)
    # ears
    el,eh=ears(0)
    if kind=="logic": el=[rotz(e,180) for e in el]; eh=[rotz(e,180) for e in eh]
    m=m+union(el)
    # exit boss (power: on -x short end, logic: on -y long wall)
    if kind=="power": boss,cuts,post,B=exit_parts(OX,4,H); rot=0
    else: boss,cuts,post,B=exit_parts(OY,5,H); rot=90
    m=m+rotz(boss,rot)
    m=m-box(-CX/2,CX/2,-CY/2,CY/2,FLOOR,H+1)
    for c in cuts: m=m-rotz(c,rot)
    for h in eh: m=m-h
    for sx in (-1,1):
        for sy in (-1,1): m=m-cyl(sx*LUGX,sy*LUGY,H-14.0,H+1,1.3)
    # vents (power) : 3 downward-louvered slots on +x end wall
    if kind=="power":
        for zc in (22.0,28.0,34.0):
            s=Manifold.cube((8,24,2.0),True).rotate((0,TH,0)).translate((OX-WALL/2,0,zc))
            m=m-s
    else:
        pts=[]
        for x in (-OX-1,-OX+WALL+0.5):
            for (y,z) in [(-7,19),(7,19),(7,26),(4,29),(-4,29),(-7,26)]:
                pts.append((x,9.0+y,z))
        m=m-Manifold.hull_points(pts)
    # standoffs, pilots, locator ledges
    for sx in (-1,1):
        for sy in (-1,1):
            so=cyl(sx*32,sy*22,FLOOR-0.2,FLOOR+SO_H,2.75)-cyl(sx*32,sy*22,FLOOR+1.0,FLOOR+SO_H+1,1.0,24)
            m=m+so
            zt=FLOOR+SO_H+BT+2.0
            lx=sorted((sx*35.2,sx*36.2)); ly=sorted((sy*19.0,sy*26.2))
            m=m+box(lx[0],lx[1],ly[0],ly[1],FLOOR-0.2,zt)
            lx=sorted((sx*29.0,sx*36.2)); ly=sorted((sy*25.2,sy*26.2))
            m=m+box(lx[0],lx[1],ly[0],ly[1],FLOOR-0.2,zt)
    for p in post: m=m+rotz(p,rot)
    return m

def lid(kind):
    pl=box(-LUGX,LUGX,-LUGY,LUGY,0,3.0)
    for sx in (-1,1):
        for sy in (-1,1): pl=pl+cyl(sx*LUGX,sy*LUGY,0,3.0,4.0)
    for sx in (-1,1):
        for sy in (-1,1): pl=pl-cyl(sx*LUGX,sy*LUGY,-1,4,1.7)
    sk=box(-LUGX,LUGX,-LUGY,LUGY,3.0,9.0)-box(-OX-0.4,OX+0.4,-OY-0.4,OY+0.4,2.9,9.1)
    for sx in (-1,1):
        for sy in (-1,1): sk=sk-cyl(sx*LUGX,sy*LUGY,0,10,4.6)
    if kind=="logic":
        sk=sk-box(-OX-3,-OX+1,9-8.5,9+8.5,0,10)                  # USB relief
        sk=sk-box(-33.75-1,33.75+1,-OY-3,-OY+1,0,10)            # exit boss relief
    lip=box(-35.7,35.7,-25.7,25.7,2.9,6.0)-box(-33.7,33.7,-23.7,23.7,2.8,6.1)
    return pl+sk+lip

def to_tm(m):
    mesh=m.to_mesh()
    return trimesh.Trimesh(np.array(mesh.vert_properties[:,:3]),np.array(mesh.tri_verts),process=True)

files={"11_power_board_box_base_x1.stl":base("power"),"12_power_board_box_lid_x1.stl":lid("power"),
       "13_logic_board_box_base_x1.stl":base("logic"),"14_logic_board_box_lid_x1.stl":lid("logic")}
res={}
for n,m in files.items():
    t=to_tm(m); t.export(OUT+n); res[n]=t
    # overhang analysis
    nz=t.face_normals[:,2]; zc=t.triangles_center[:,2]
    steep=(nz<-0.7072)&(zc>0.05)
    flat_bad=[]
    if steep.any():
        idx=np.where(steep)[0]
        sub=t.submesh([idx],append=True,only_watertight=False)
        for comp in sub.split(only_watertight=False):
            e=comp.bounds[1]-comp.bounds[0]
            flat_bad.append((round(comp.area,1),[round(float(v),1) for v in e],round(float(comp.bounds[0][2]),1)))
    print(n,"wt",t.is_watertight,"wind",t.is_winding_consistent,"bodies",len(t.split(only_watertight=False)),"zmin",round(float(t.bounds[0][2]),3),
          "bbox",[round(float(v),1) for v in t.extents],"vol_cm3",round(t.volume/1000,2),"g",round(t.volume/1000*1.04*0.55,1))
    print("  down-facing >45deg comps (area,extent,z):",flat_bad)
