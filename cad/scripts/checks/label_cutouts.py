""": labeled cutout sheets for r3_17a / r3_17b. Reads geometry from enclosure37_unified.py."""
import sys
sys.path.insert(0, "project files")
sys.path.insert(0, "project files")
import numpy as np, trimesh
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from render_detail import render, Cam
import enclosure37_unified as E

D = "project files"
B = trimesh.load(D + "r3_17a_unified_enclosure_base_x1.stl")
L = trimesh.load(D + "r3_17b_unified_enclosure_lid_x1.stl")
OUT = "project files"

RIM = E.RIM
DPI = 100

def crop_render(mesh, color, cam, W, H, margin=0.03, pad=6):
    img, px = render([(mesh, color)], cam, W, H, margin=margin)
    dark = (img < 0.985).any(axis=2)
    ys, xs = np.where(dark)
    x0 = max(xs.min() - pad, 0); x1 = min(xs.max() + pad + 1, W)
    y0 = max(ys.min() - pad, 0); y1 = min(ys.max() + pad + 1, H)
    c = img[y0:y1, x0:x1]
    def pxc(p):
        q = px(p); return np.array([q[0] - x0, q[1] - y0])
    return c, pxc

class Sheet:
    def __init__(self, Wp, Hp):
        self.Wp, self.Hp = Wp, Hp
        self.fig = plt.figure(figsize=(Wp / DPI, Hp / DPI), dpi=DPI, facecolor="white")
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, Wp); self.ax.set_ylim(Hp, 0); self.ax.axis("off")
        self.texts = []
    def place(self, img, pxc, x, y, scale=1.0):
        h, w = img.shape[:2]
        w2, h2 = w * scale, h * scale
        self.ax.imshow(img, extent=(x, x + w2, y + h2, y), interpolation="lanczos", zorder=1)
        def P(p3):
            q = pxc(p3) * scale
            return np.array([x + q[0], y + q[1]])
        return P, (x, y, w2, h2)
    def title(self, x, y, s, size=34, weight="bold", ha="center", color="#111"):
        self.ax.text(x, y, s, fontsize=size, fontweight=weight, ha=ha, va="center", color=color, zorder=5)
    def view_label(self, box, s, dy=-34, size=24):
        x, y, w, h = box
        self.ax.text(x + w / 2, y + dy, s, fontsize=size, fontweight="bold", ha="center", va="center", color="#1c3d5a", zorder=5)
    def callout(self, target, txy, s, size=19, ha="center", va="center", color="#0b2545", rad=0.0, fc="#ffffff"):
        t = self.ax.annotate(s, xy=tuple(target), xytext=tuple(txy), fontsize=size, fontweight="bold",
                             ha=ha, va=va, color=color, zorder=6, linespacing=1.25,
                             bbox=dict(boxstyle="round,pad=0.35", fc=fc, ec=color, lw=1.6),
                             arrowprops=dict(arrowstyle="-|>", color=color, lw=2.2, shrinkA=4, shrinkB=2,
                                             connectionstyle="arc3,rad=%s" % rad, mutation_scale=22))
        self.texts.append(t)
        return t
    def note(self, x, y, s, size=18, ha="left", va="center", color="#333", weight="normal"):
        self.ax.text(x, y, s, fontsize=size, ha=ha, va=va, color=color, fontweight=weight, zorder=5, linespacing=1.3)
    def save(self, path):
        self.fig.savefig(path, dpi=DPI, facecolor="white")
        plt.close(self.fig)

def fmt(v):
    s = ("%.2f" % v).rstrip("0").rstrip(".")
    return s
