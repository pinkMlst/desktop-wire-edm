"""Board models for the unified enclosure, world frame (X right, Y rear/toward lid, Z up)."""
import sys
sys.path.insert(0, "project files")
import numpy as np, trimesh
import enclosure37_unified as E

def B(x0, x1, y0, y1, z0, z1):
    x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1))
    m = trimesh.creation.box(extents=(x1 - x0, y1 - y0, z1 - z0))
    m.apply_translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2))
    return m

def CY(d, y0, y1, x, z, seg=28):
    m = trimesh.creation.cylinder(radius=d / 2, height=abs(y1 - y0), sections=seg)
    m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
    m.apply_translation((x, (y0 + y1) / 2, z))
    return m

YB0 = E.BD_Y0            # 349.2 board back
YB1 = YB0 + 1.6          # 350.8 board front (component side)

def perf_holes(x0, x1, z0, z1):
    hs = []
    for x in np.arange(x0 + 1.27, x1 - 1.0, 2.54):
        for z in np.arange(z0 + 1.27, z1 - 1.0, 2.54):
            hs.append(CY(1.0, YB0 - 0.1, YB1 + 0.1, x, z, 8))
    return trimesh.util.concatenate(hs)

def terminal_y(x0, x1, z0, n=2):
    YB1 = E.PERF_Y0 + 1.6    # Logic board terminals follow the Logic perfboard
    """5.08 mm pitch screw terminal, wires enter from +Y face"""
    zl = 5.08 * n + 2.0
    m = B(x0, x1, YB1, YB1 + 10.0, z0, z0 + zl)
    parts = [m]
    for i in range(n):
        parts.append(CY(3.0, YB1 + 9.9, YB1 + 10.3, (x0 + x1) / 2, z0 + 1.0 + 2.54 + 5.08 * i, 14))
    return trimesh.util.concatenate(parts), zl

def logic_board():
    YB0 = E.PERF_Y0
    YB1 = YB0 + 1.6
    out = []
    x0, x1 = E.LB; z0, z1 = E.LB_Z
    pcb = B(x0, x1, YB0, YB1, z0, z1)
    hs = [CY(3.2, YB0 - 0.1, YB1 + 0.1, hx, hz, 16) for hx, hz in E.board_holes()[0]]
    pcb = trimesh.boolean.difference([pcb] + hs, engine="manifold")
    out.append(("logic_pcb", pcb, "#1f6f4a"))
    # Rev 3.8z2: Pico 51 x 21 standing vertical, USB end UP toward the top-wall notch.
    # X orientation already matches the photo; Z corrected so the connector stays inside the perfboard edge.
    px0, px1 = E.PICO_CX - 10.5, E.PICO_CX + 10.5
    pz1 = E.PICO_PCB_Z1
    pz0 = pz1 - 51.0
    for sx0, sx1 in ((px0 + 0.3, px0 + 2.9), (px1 - 2.9, px1 - 0.3)):
        out.append(("logic_pico_socket", B(sx0, sx1, YB1, YB1 + 8.5, pz0 + 0.5, pz1 - 0.5), "#1d1f21"))
    out.append(("logic_pico", B(px0, px1, YB1 + 8.5, YB1 + 9.5, pz0, pz1), "#2f9e44"))
    out.append(("logic_pico_chip", B(px0 + 7.0, px0 + 14.0, YB1 + 9.5, YB1 + 10.4, pz0 + 22.0, pz0 + 29.0), "#101214"))
    ux = (px0 + px1) / 2
    out.append(("logic_pico_usb", B(ux - 3.75, ux + 3.75, YB1 + 9.5, YB1 + 12.2, E.PICO_MOUTH_Z - 5.6, E.PICO_MOUTH_Z), "#ced4da"))
    # TC4420 DIP-8 + socket, right of the Pico
    out.append(("logic_dip_socket", B(96.0, 103.6, YB1, YB1 + 4.5, 104.0, 114.2), "#495057"))
    out.append(("logic_tc4420", B(96.6, 103.0, YB1 + 4.5, YB1 + 7.8, 104.5, 113.7), "#101214"))
    # sense divider resistors, axial vertical
    for x in (107.0, 111.0):
        out.append(("logic_res", CY(2.5, YB1 + 2.0, YB1 + 2.0, x, 0, 12) if False else _axial_z(x, 106.0, 112.3, YB1 + 2.2), "#d9b36c"))
    # terminals along the bottom edge: 12 V in, gate out, sense
    for (tx, col, nm) in ((67.5, "#1c7ed6", "t12"), (80.0, "#fcc419", "tgate"), (97.0, "#15aabf", "tsense")):
        t, zl = terminal_y(tx, tx + 7.5, z0 + 1.4)
        out.append(("logic_" + nm, t, col))
    # board screws
    for hx, hz in E.board_holes()[0]:
        out.append(("logic_screw", trimesh.util.concatenate([CY(5.6, YB1, YB1 + 1.6, hx, hz, 16)]), "#868e96"))
    return out

def _axial_z(x, z0, z1, y):
    m = trimesh.creation.cylinder(radius=1.25, height=z1 - z0, sections=14)
    m.apply_translation((x, y, (z0 + z1) / 2))
    l1 = trimesh.creation.cylinder(radius=0.35, height=2.2, sections=8); l1.apply_translation((x, y, z0 - 1.1))
    l2 = trimesh.creation.cylinder(radius=0.35, height=2.2, sections=8); l2.apply_translation((x, y, z1 + 1.1))
    return trimesh.util.concatenate([m, l1, l2])

def power_board():
    YB0 = E.PERF_Y0
    YB1 = YB0 + 1.6
    out = []
    x0, x1 = E.PB; z0, z1 = E.LB_Z
    pcb = B(x0, x1, YB0, YB1, z0, z1)
    hs = [CY(3.2, YB0 - 0.1, YB1 + 0.1, hx, hz, 16) for hx, hz in E.board_holes()[1]]
    pcb = trimesh.boolean.difference([pcb] + hs, engine="manifold")
    out.append(("power_pcb", pcb, "#b5651d"))
    # Rev 3.8z7: two 4.7 uF film capacitors mounted flat, long axes across the PCB (X).
    # Bodies remain 18.0 mm above the PCB front. Coordinates below are before the 180 degree board rotation.
    for final_z0 in (73.0, 92.0):
        fx0, fx1 = 130.5, 162.5
        out.append(("power_cap", B(x0 + x1 - fx1, x0 + x1 - fx0, YB1, YB1 + 18.0,
                                   z0 + z1 - (final_z0 + 18.0), z0 + z1 - final_z0), "#f2c230"))
    # IRFP250N TO-247 + heatsink, lower middle, tab toward +X
    out.append(("power_mosfet", B(140.0, 156.0, YB1 + 5.0, YB1 + 9.2, 76.0, 92.0), "#101214"))
    out.append(("power_tab", B(140.0, 156.0, YB1 + 9.2, YB1 + 10.2, 76.0, 92.0), "#ced4da"))
    hsb = B(136.5, 160.0, YB1 + 10.2, YB1 + 14.0, 74.0, 94.0)
    fins = [B(136.5 + 1.0 + i * 4.6, 136.5 + 2.5 + i * 4.6, YB1 + 14.0, YB1 + 17.5, 74.0, 94.0) for i in range(5)]
    out.append(("power_heatsink", trimesh.util.concatenate([hsb] + fins), "#adb5bd"))
    # SR5200 diode
    d = trimesh.creation.cylinder(radius=2.65, height=7.5, sections=20); d.apply_translation((166.0, YB1 + 5.0, 84.0))
    out.append(("power_diode", d, "#343a40"))
    # terminals on the -X edge (toward partition A jumpers) : HV in, sense, gate, spark
    for (tz, col, nm) in ((72.0, "#e03131", "tpsu"), (86.0, "#15aabf", "tsense"), (100.0, "#fcc419", "tgate"), (114.0, "#7048e8", "tspark")):
        t = B(x0 + 0.6, x0 + 8.1, YB1, YB1 + 10.0, tz, tz + 12.16)
        out.append(("power_" + nm, t, col))
    for hx, hz in E.board_holes()[1]:
        out.append(("power_screw", CY(5.6, YB1, YB1 + 1.6, hx, hz, 16), "#868e96"))
    # Rev 3.8z4: the designer flipped the power board 180 degrees in its own plane.
    # MOSFET and heatsink are now toward the top wall; components still face +Y.
    # The four mounting holes are symmetric, so existing standoffs remain.
    T = np.eye(4)
    T[0, 0] = -1.0
    T[2, 2] = -1.0
    T[0, 3] = x0 + x1
    T[2, 3] = z0 + z1
    for _, m, _ in out:
        m.apply_transform(T)
    return out

def uno_board():
    """Uno local: lx along 68.58 from USB end, ly along 53.34.
    : flipped 180 deg about the bay centre: USB end at bottom (-Z), ly=0 edge at -X (E.UB[0])."""
    out = []
    def W(lx0, lx1, ly0, ly1):
        if E.UNO_FLIP:
            return (E.UB[0] + ly0, E.UB[0] + ly1, E.UB_Z[0] + lx0, E.UB_Z[0] + lx1)
        return (E.UB[1] - ly1, E.UB[1] - ly0, E.UB_Z[1] - lx1, E.UB_Z[1] - lx0)
    def bx(lx0, lx1, ly0, ly1, ya, yb):
        x0, x1, z0, z1 = W(lx0, lx1, ly0, ly1)
        return B(x0, x1, ya, yb, z0, z1)
    P0 = YB0; P1 = P0 + 1.6
    H1 = P1 + 11.0
    S1 = H1 + 1.6
    K1 = S1 + 8.5
    D1 = K1 + 1.6
    pcb = bx(0, 68.58, 0, 53.34, P0, P1)
    hs = [CY(3.2, P0 - 0.1, P1 + 0.1, hx, hz, 16) for hx, hz in E.board_holes()[2]]
    pcb = trimesh.boolean.difference([pcb] + hs, engine="manifold")
    out.append(("uno_pcb", pcb, "#0b7285"))
    # USB-B shell: 12 wide centred board y 38.1, 10.9 tall, protrudes 6.3 past the USB end
    out.append(("uno_usb", bx(-6.3, 9.7, 32.1, 44.1, P1, P1 + 10.9), "#c0c6cc"))
    out.append(("uno_usb_mouth", bx(-6.35, -6.0, 34.1, 42.1, P1 + 2.0, P1 + 8.9), "#2b2f33"))
    # DC jack
    out.append(("uno_dc", bx(-2.6, 11.0, 3.4, 13.4, P1, P1 + 11.0), "#1d1f21"))
    # stacking headers
    out.append(("uno_hdr_a", bx(18.0, 66.0, 1.27, 3.81, P1, H1), "#1d1f21"))
    out.append(("uno_hdr_b", bx(18.0, 66.0, 49.53, 52.07, P1, H1), "#1d1f21"))
    out.append(("uno_mcu", bx(27.5, 62.7, 12.6, 20.2, P1, P1 + 4.0), "#2b2f33"))
    # CNC shield
    out.append(("shield_pcb", bx(0, 68.58, 0, 53.34, H1, S1), "#c92a2a"))
    # blue 12-36 V terminal, low ly, USB edge; wire entry faces +X (ly small)
    out.append(("shield_term", bx(1.0, 11.5, 3.0, 16.0, S1, S1 + 10.0), "#1971c2"))
    rst = CY(3.6, S1, S1 + 3.0, 0, 0)
    x0, x1, z0, z1 = W(6.35, 6.35, 49.4, 49.4)
    rst.apply_translation((x0, 0, z0)); out.append(("shield_rst", rst, "#e9ecef"))
    ROW = 36.0
    for xc in (24.0, 43.0):
        out.append(("drv_sock_a", bx(xc - 7.0, xc - 4.4, ROW - 10.1, ROW + 10.1, S1, K1), "#1d1f21"))
        out.append(("drv_sock_b", bx(xc + 4.4, xc + 7.0, ROW - 10.1, ROW + 10.1, S1, K1), "#1d1f21"))
        out.append(("a4988", bx(xc - 7.6, xc + 7.6, ROW - 10.1, ROW + 10.1, K1, D1), "#862e2e"))
        out.append(("a4988_sink", bx(xc - 4.5, xc + 4.5, ROW - 4.5, ROW + 4.5, D1, D1 + 4.5), "#ced4da"))
    for xc in (24.0, 43.0):
        out.append(("drv_sock_c", bx(xc - 7.0, xc - 4.4, 6.0, 26.3, S1, K1), "#1d1f21"))
        out.append(("drv_sock_d", bx(xc + 4.4, xc + 7.0, 6.0, 26.3, S1, K1), "#1d1f21"))
    for xc in (33.5, 52.5):
        out.append(("motor_hdr", bx(xc - 1.3, xc + 1.3, ROW - 5.1, ROW + 5.1, S1, K1), "#1d1f21"))
    out.append(("endstop_hdr", bx(62.0, 67.0, 20.0, 40.0, S1, K1), "#1d1f21"))
    for hx, hz in E.board_holes()[2]:
        out.append(("uno_screw", CY(5.6, P1, P1 + 2.0, hx, hz, 16), "#adb5bd"))
    return out

def all_boards():
    return {"logic": logic_board(), "power": power_board(), "uno": uno_board()}

if __name__ == "__main__":
    for k, items in all_boards().items():
        m = trimesh.util.concatenate([i[1] for i in items])
        print(k, np.round(m.bounds, 2).tolist())
    print("rim", E.RIM, "lid inner lip", E.RIM - 2.0)
