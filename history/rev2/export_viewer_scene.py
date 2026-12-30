
import sys, json, math, base64
sys.path.insert(0,'project files')
import numpy as np
from scene_wirefeed import build, C_Y_NOM, tangent_pt
import build_wirefeed as wf
S,p=build(blank=(80.0,80.0,50.0))
GROUP = {}
for n in S:
    k=S[n].kind
    if n in ('tank','tank_rim','tank_cradle'): g='tank'
    elif n.startswith('bar_') or n in ('col','arm_up') or n.startswith('plate01'): g='frame'
    elif n in ('p11','p12','p13','p14'): g='elec'
    elif n in ('p07','p07b','p07c','blank'): g='work'
    elif n.startswith('wire') or n=='lead_black': g='wire'
    elif n in ('p08','p08b','p09','p09b','p09d_A','p09d_B','p10','motor_take','shaft_take','spool_take','spool_supply','brg_front','bolt_front','bolthead_front','nut_front','bolt_rear','bolthead_rear','nut_rear','nozzle_power','nozzle_guide','ring_terminal','washer_m6','nut_m6','bolt_spool','bolthead_spool','nut_adjust','nut_lock'): g='wire'
    else: g='motion'
    GROUP[n]=g
YMOV={'carY','p05','beam','railX','carX','p03_X','p04_X','p06','brg_leg','motX','shaftX','coupX','screwX','brgX','p07','p07b','p07c','blank'}
XMOV={'carX','p07','p07b','p07c','blank'}
items=[]; verts=[]; idx=[]; vo=0; io=0
for n,it in S.items():
    if it.kind=='wire': continue
    m=it.man.simplify(0.25)
    me=m.to_mesh(); V=np.asarray(me.vert_properties)[:,:3]; F=np.asarray(me.tri_verts)
    q=np.clip(np.round((V+100.0)/0.01),0,65535).astype(np.uint16)
    items.append(dict(n=n,g=GROUP[n],mv=('xy' if n in XMOV else 'y' if n in YMOV else ''),c=it.color,k=it.kind,vo=vo,vn=len(V),io=io,tn=len(F)))
    verts.append(q.reshape(-1)); idx.append(F.astype(np.uint16).reshape(-1)); vo+=len(V); io+=len(F)
vb=np.concatenate(verts).astype('<u2').tobytes(); ib=np.concatenate(idx).astype('<u2').tobytes()
# wires
YW=wf.YW
T1=[float(v) for v in p['T1']]; T2=[float(v) for v in p['T2']]; P2=[float(v) for v in p['P2']]; Pt=[float(v) for v in p['P_top']]
def arc(cy,cz,R,a0,a1,n=14): return [(cy+R*math.cos(math.radians(a)),cz+R*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
ret=arc(wf.Y_BRG_F,wf.Z_BRG_F,wf.R_WIRE_BRG,180,270)+arc(wf.Y_PUL_R,wf.Z_PUL_R,wf.R_WIRE_PUL,270,360)+[(wf.Y_RET,wf.FAIR_Z0+7.0),(P2[0],P2[1]),(T2[0],T2[1])]
X=165.0
wires=[dict(c='#d6336c',pts=[[X,YW,Pt[1]],[X,YW,wf.Z_BRG_F]]),dict(c='#2b8a3e',pts=[[X,Pt[0],Pt[1]],[X,T1[0],T1[1]]]),dict(c='#1c7ed6',pts=[[X,a,b] for a,b in ret])]
meta=dict(items=items,wires=wires,nv=int(vo),nt=int(io),yw=YW,cyn=C_Y_NOM,
  lip=wf.Y_FRONT_LIP,ret=wf.Y_RET,pock=dict(x=wf.POCK_X,y0=wf.POCK_Y0,y1=wf.POCK_Y1,z0=wf.BLANK_Z0))
json.dump(dict(meta=meta,v=base64.b64encode(vb).decode(),i=base64.b64encode(ib).decode()),open('project files','w'))
print('items',len(items),'verts',vo,'tris',io,'vb',len(vb),'ib',len(ib))
