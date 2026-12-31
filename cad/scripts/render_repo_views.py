from pathlib import Path

import json, base64, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

SCENE = str(Path(__file__).resolve().parents[1] / "viewer" / "viewer_scene.json")
OUT = str(Path(__file__).resolve().parents[2] / "docs" / "images")

def load_scene():
    d = json.load(open(SCENE))
    V = (np.frombuffer(base64.b64decode(d["v"]), dtype="<u2").astype(np.float64) * 0.01 - 130.0).reshape(-1, 3)
    F = np.frombuffer(base64.b64decode(d["i"]), dtype="<u2").astype(np.int64).reshape(-1, 3)
    parts = []
    for it in d["meta"]["items"]:
        tris = F[it["io"]:it["io"] + it["tn"]] + it["vo"]
        if len(tris) == 0:
            continue
        parts.append(dict(name=it["n"], g=it["g"], k=it["k"], color=it["c"], V=V, F=tris))
    return parts

def hex2rgb(h):
    return np.array([int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)], dtype=np.float64) / 255.0

def camera(elev, azim):
    e, a = math.radians(elev), math.radians(azim)
    # view direction (from camera toward scene)
    fwd = np.array([-math.cos(e) * math.cos(a), -math.cos(e) * math.sin(a), -math.sin(e)])
    up0 = np.array([0, 0, 1.0])
    right = np.cross(fwd, up0); right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    return right, up, fwd

def weld(P, tol=1e-3):
    q = np.round(P / tol).astype(np.int64)
    _, inv = np.unique(q, axis=0, return_inverse=True)
    return inv.reshape(-1)

def part_edges(P, T, feat_deg=28.0, view=None):
    """Return edge segments (feature + silhouette) as Nx2x3."""
    inv = weld(P)
    W = inv[T]  # welded indices per triangle corner
    fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])
    nl = np.linalg.norm(fn, axis=1, keepdims=True); nl[nl == 0] = 1
    fn = fn / nl
    edges = {}
    for ti in range(len(T)):
        for k in range(3):
            a, b = W[ti, k], W[ti, (k + 1) % 3]
            key = (min(a, b), max(a, b))
            edges.setdefault(key, []).append(ti)
    # representative coordinate for welded vertex
    rep = {}
    for i, w in enumerate(inv):
        if w not in rep:
            rep[w] = P[i]
    segs = []
    cosf = math.cos(math.radians(feat_deg))
    facing = fn @ (-view) if view is not None else None
    for (a, b), ts in edges.items():
        draw = False
        if len(ts) == 1:
            draw = True
        else:
            n0 = fn[ts[0]]
            for t in ts[1:]:
                if np.dot(n0, fn[t]) < cosf:
                    draw = True
                    break
            if not draw and facing is not None:
                s = [facing[t] > 0 for t in ts]
                if any(s) and not all(s):
                    draw = True
        if draw:
            segs.append((rep[a], rep[b]))
    return segs

def smooth_normals(P, T, crease_deg=40.0):
    """Per-corner normals: average adjacent face normals within crease angle."""
    inv = weld(P)
    fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])
    area = np.linalg.norm(fn, axis=1, keepdims=True)
    fnu = fn / np.where(area == 0, 1, area)
    vert_faces = {}
    for ti in range(len(T)):
        for k in range(3):
            vert_faces.setdefault(inv[T[ti, k]], []).append(ti)
    N = np.zeros((len(T), 3, 3))
    cosc = math.cos(math.radians(crease_deg))
    for ti in range(len(T)):
        for k in range(3):
            acc = np.zeros(3)
            for tj in vert_faces[inv[T[ti, k]]]:
                if np.dot(fnu[ti], fnu[tj]) >= cosc:
                    acc += fn[tj]
            n = np.linalg.norm(acc)
            N[ti, k] = acc / n if n > 0 else fnu[ti]
    return N

def render(parts, path, elev=25, azim=-55, width=1800, hide=(), only=None, title=None, subtitle=None, margin=0.06, bg=(255, 255, 255), ss=2, transparent_tank=True):
    right, up, fwd = camera(elev, azim)
    W, H = width * ss, int(width * 0.66) * ss
    sel = []
    for p in parts:
        if p["name"] in hide:
            continue
        if only is not None and not only(p):
            continue
        sel.append(p)
    allP = np.concatenate([p["V"][np.unique(p["F"])] for p in sel])
    xs, ys = allP @ right, allP @ up
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    span = max(xs.max() - xs.min(), (ys.max() - ys.min()) * W / H)
    scale = W * (1 - 2 * margin) / span
    zbuf = np.full((H, W), np.inf)
    img = np.ones((H, W, 3)) * np.array(bg) / 255.0
    alpha_buf = np.zeros((H, W))
    light = -fwd * 0.6 + up * 0.7 - right * 0.35
    light /= np.linalg.norm(light)
    fill = right * 0.5 - up * 0.2 - fwd * 0.4
    fill /= np.linalg.norm(fill)
    edge_jobs = []
    transparent = []
    for p in sel:
        P = p["V"]; T = p["F"]
        base = hex2rgb(p["color"])
        is_tank = p["k"] == "tank" and transparent_tank
        N = smooth_normals(P, T)
        sx = (P @ right - cx) * scale + W / 2
        sy = H / 2 - (P @ up - cy) * scale
        sz = P @ fwd
        for ti in range(len(T)):
            idx = T[ti]
            x0, x1, x2 = sx[idx]; y0, y1, y2 = sy[idx]
            minx, maxx = int(max(0, math.floor(min(x0, x1, x2)))), int(min(W - 1, math.ceil(max(x0, x1, x2))))
            miny, maxy = int(max(0, math.floor(min(y0, y1, y2)))), int(min(H - 1, math.ceil(max(y0, y1, y2))))
            if minx > maxx or miny > maxy:
                continue
            den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
            if abs(den) < 1e-9:
                continue
            gx, gy = np.meshgrid(np.arange(minx, maxx + 1) + 0.5, np.arange(miny, maxy + 1) + 0.5)
            w0 = ((y1 - y2) * (gx - x2) + (x2 - x1) * (gy - y2)) / den
            w1 = ((y2 - y0) * (gx - x2) + (x0 - x2) * (gy - y2)) / den
            w2 = 1 - w0 - w1
            inside = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
            if not inside.any():
                continue
            z = w0 * sz[idx[0]] + w1 * sz[idx[1]] + w2 * sz[idx[2]]
            sub = zbuf[miny:maxy + 1, minx:maxx + 1]
            if is_tank:
                transparent.append((miny, maxy, minx, maxx, inside, z, base))
                continue
            m = inside & (z < sub)
            if not m.any():
                continue
            n = w0[..., None] * N[ti, 0] + w1[..., None] * N[ti, 1] + w2[..., None] * N[ti, 2]
            n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)
            # two-sided
            flip = (n @ fwd) > 0
            n = np.where(flip[..., None], -n, n)
            diff = np.clip(n @ light, 0, 1)
            dif2 = np.clip(n @ fill, 0, 1)
            hv = light - fwd; hv /= np.linalg.norm(hv)
            spec = np.clip(n @ hv, 0, 1) ** 28
            shade = 0.34 + 0.58 * diff + 0.14 * dif2
            col = np.clip(base[None, None, :] * shade[..., None] + 0.22 * spec[..., None], 0, 1)
            tile = img[miny:maxy + 1, minx:maxx + 1]
            tile[m] = col[m]
            sub[m] = z[m]
        segs = part_edges(P, T, view=fwd)
        edge_jobs.append((segs, is_tank))
    # transparent tank: blend where in front
    for (miny, maxy, minx, maxx, inside, z, base) in transparent:
        sub = zbuf[miny:maxy + 1, minx:maxx + 1]
        m = inside & (z < sub)
        tile = img[miny:maxy + 1, minx:maxx + 1]
        tile[m] = tile[m] * 0.78 + base * 0.22
    # edges
    pix = Image.fromarray((img * 255).astype(np.uint8))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(ov)
    for segs, is_tank in edge_jobs:
        for a, b in segs:
            pa = ((a @ right - cx) * scale + W / 2, H / 2 - (a @ up - cy) * scale)
            pb = ((b @ right - cx) * scale + W / 2, H / 2 - (b @ up - cy) * scale)
            # depth test at samples
            za, zb = a @ fwd, b @ fwd
            ok = 0; tot = 0
            for t in np.linspace(0.05, 0.95, 9):
                x = pa[0] + (pb[0] - pa[0]) * t; y = pa[1] + (pb[1] - pa[1]) * t
                xi, yi = int(x), int(y)
                if 0 <= xi < W and 0 <= yi < H:
                    tot += 1
                    zz = za + (zb - za) * t
                    if zz <= zbuf[yi, xi] + 0.35:
                        ok += 1
            if tot and ok / tot >= 0.5:
                col = (40, 40, 40, 110) if is_tank else (25, 25, 25, 235)
                dr.line([pa, pb], fill=col, width=max(1, int(1.3 * ss)))
    pix = Image.alpha_composite(pix.convert("RGBA"), ov).convert("RGB")
    pix = pix.resize((W // ss, H // ss), Image.LANCZOS)
    if title:
        band = 110
        canvas = Image.new("RGB", (pix.width, pix.height + band), (255, 255, 255))
        canvas.paste(pix, (0, band))
        d2 = ImageDraw.Draw(canvas)
        try:
            f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 40)
            f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 24)
        except Exception:
            f1 = f2 = ImageFont.load_default()
        d2.text((40, 18), title, fill=(20, 20, 20), font=f1)
        if subtitle:
            d2.text((40, 68), subtitle, fill=(80, 80, 80), font=f2)
        pix = canvas
    pix.save(path)
    print("saved", path, pix.size)

if __name__ == "__main__":
    parts = load_scene()
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    bench = {"psu_body", "psu_panel", "psu_display", "psu_knobs", "psu_post_pos", "psu_post_neg", "psu_switch", "s12", "w221p", "w221g", "w221p_lev", "w221g_lev", "w221_spacers", "pump12"}
    if which in ("all", "full"):
        render(parts, f"{OUT}/render_full_machine.png", elev=24, azim=-58, width=2000, hide=bench | {"u_uno_stack_envelope", "u_uno_wire_bend"},
               title="Desktop Wire EDM, Rev 3.8z9 / 3.8w4", subtitle="2020 V-slot frame, MGN12H rails, Tr8x2 lead screws, moving wire C-frame, stationary dielectric tank, unified electronics enclosure")
        render(parts, f"{OUT}/render_full_machine_rear.png", elev=22, azim=128, width=2000, hide=bench | {"u_uno_stack_envelope", "u_uno_wire_bend"},
               title="Desktop Wire EDM, rear view", subtitle="Unified 3-board enclosure on the rear columns, X and Y stepper motors, 50 W resistor on the rear extrusion")
    if which in ("all", "xgantry"):
        keep_prefix = ("p08", "p09", "p10", "pul_", "bolt_F", "nut_F", "nozzle", "ring_terminal", "spool", "motor_take", "shaft_take", "brg_front", "bolt_front", "bolthead_front", "nut_front", "bolt_rear", "bolthead_rear", "nut_rear", "sp09e", "wire_", "lead_black", "felt", "washer_spool", "nut_adjust", "bolt_spool", "carX", "nutX", "nboltX", "cscrew_r", "cnut_r", "washer_m6", "nut_m6")
        render(parts, f"{OUT}/render_x_gantry.png", elev=18, azim=-62, width=1800,
               only=lambda p: p["name"].startswith(keep_prefix) and p["g"] in ("cframe", "supply"),
               title="X gantry: moving wire C-frame", subtitle="r3_08 carriage, r3_08d upper arm, r3_08c nozzle holder, r3_09 lower arm, supply spool cradle and direct-drive take-up")
    if which in ("all", "nozzle"):
        keep = ("p08c", "pul_F3", "bolt_F3", "nut_F3", "pul_F4", "bolt_F4", "nut_F4", "nozzle_power", "ring_terminal", "washer_m6", "nut_m6")
        render(parts, f"{OUT}/render_nozzle_holder.png", elev=14, azim=-35, width=1500,
               only=lambda p: p["name"] in keep,
               title="r3_08c upper nozzle holder, Rev 3.8w4", subtitle="MK8 nozzle with two guide bearings (F3 fixed, F4 in the adjustable slot) that set the wire entry angle")
    if which in ("all", "enclosure"):
        render(parts, f"{OUT}/render_enclosure_open.png", elev=38, azim=112, width=1800,
               only=lambda p: p["g"] in ("elec", "encl") and p["name"] not in bench and p["name"] != "r3_17b" and p["name"] not in ("u_uno_stack_envelope", "u_uno_wire_bend") and not p["name"].startswith(("res", "p16")),
               title="Unified 3-board enclosure, Rev 3.8z9, lid removed", subtitle="Logic/Pico bay, Power bay (MOSFET at top), Uno + CNC Shield bay, PWM controller, lid busbar studs")
