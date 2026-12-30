import sys; sys.path.insert(0,"project files")
from r3_lib import to_tm
import numpy as np, trimesh
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
def iso(ax, parts, center, span, el, az, title="", crop=None):
    L = np.array([0.4,-0.6,0.7]); L/=np.linalg.norm(L)
    for m,col in parts:
        t = m if isinstance(m, trimesh.Trimesh) else to_tm(m)
        if crop is not None:
            t = t.slice_plane(crop[0], crop[1], cap=True)
        tri = t.triangles
        n = t.face_normals
        sh = np.clip(n @ L, 0, 1)*0.55 + 0.45
        base = np.array(hexrgb(col) if isinstance(col, str) else col)
        cols = np.c_[sh[:,None]*base[None,:], np.ones(len(sh))]
        ax.add_collection3d(Poly3DCollection(tri, facecolor=cols, edgecolor='none'))
        # feature edges
        try:
            ea = t.face_adjacency_angles > np.radians(25)
            from mpl_toolkits.mplot3d.art3d import Line3DCollection
            segs = t.vertices[t.face_adjacency_edges[ea]]
            ax.add_collection3d(Line3DCollection(segs, colors=(0,0,0,0.35), linewidths=0.4))
        except Exception as e: pass
    cx,cy,cz = center
    ax.set_xlim(cx-span/2, cx+span/2); ax.set_ylim(cy-span/2, cy+span/2); ax.set_zlim(cz-span/2, cz+span/2)
    ax.set_box_aspect((1,1,1)); ax.view_init(el, az); ax.set_axis_off(); ax.set_title(title, fontsize=9)
def hexrgb(h):
    h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
