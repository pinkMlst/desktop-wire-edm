
P = "project files"
s = open(P + "render_rev3.py").read()
def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)
rep('sup = S["wire_supply"].man; \n', '')
rep('for n in ("wire_cut", "wire_return", "wire_supply"):', 'for n in ("wire_cut", "wire_return", "wire_sup_static", "wire_sup_carr"):')
rep('axs.text(Y_RET - 40, 165, "supply spool + yoke", fontsize=8, color="#555")',
 '''axs.text(SPOOL["y"], SPOOL["z"] + 30, "stationary supply spool\\n(X 273..305, behind the beam)", fontsize=8, color="#c2410c", ha="center", zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.annotate("F3 623 pulley above guide\\nwire drops plumb at Y %.0f" % YW, xy=(F3_Y, F3_Z), xytext=(20, 222), fontsize=8, color="#7c2d12", arrowprops=dict(arrowstyle="->", color="#7c2d12"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.annotate("F2 on saddle\\n(wire in Z=180 plane)", xy=(F2_Y, Z_RUN), xytext=(235, 205), fontsize=8, color="#7c2d12", arrowprops=dict(arrowstyle="->", color="#7c2d12"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.annotate("r3_17 shelf + web\\n(on beam front T-slot)", xy=(380, 158), xytext=(350, 112), fontsize=8, color="#1971c2", arrowprops=dict(arrowstyle="->", color="#1971c2"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axs.annotate("rear gusset + enclosure", xy=(345, 100), xytext=(300, 40), fontsize=8, color="#1971c2", arrowprops=dict(arrowstyle="->", color="#1971c2"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))''')
rep('cab_line(axp, 0, 1, XC, YT_NOM, 2.2, 1.0)\n', '''cab_line(axp, 0, 1, XC, YT_NOM, 2.2, 1.0)
for xw_, ls_, lw_ in [(XC, "-", 1.8), (XW_MIN, "--", 1.0), (XW_MAX, "--", 1.0)]:
    st_, sp_, ca_ = sc.wire_polys(xw_)
    for pl_ in (st_, sp_, ca_):
        q_ = np.array(pl_); axp.plot(q_[:, 0], q_[:, 1], color="#f08c00", lw=lw_, ls=ls_, zorder=29)
axp.annotate("supply wire: spool -> F1 -> run along Y %.0f -> F2 (on C-frame)" % Y_RUN, xy=(200, Y_RUN), xytext=(120, 232), fontsize=8, color="#c2410c", arrowprops=dict(arrowstyle="->", color="#c2410c"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axp.annotate("stationary spool\\nX 273..305, Y 404..452", xy=(289, 428), xytext=(330, 455), fontsize=8, color="#c2410c", arrowprops=dict(arrowstyle="->", color="#c2410c"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axp.annotate("2020 column (cut 108.0)\\n+ front T plates + rear gusset", xy=(72, 330), xytext=(-68, 300), fontsize=8, color="#1971c2", arrowprops=dict(arrowstyle="->", color="#1971c2"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
axp.annotate("2020 column (cut 108.0)", xy=(228, 330), xytext=(300, 330), fontsize=8, color="#1971c2", arrowprops=dict(arrowstyle="->", color="#1971c2"), zorder=31, bbox=dict(fc="white", ec="none", alpha=0.85, pad=1))
''')
rep("Desktop Wire EDM Rev 3.1:", "Desktop Wire EDM Rev 3.2:")
rep("PSU + Uno + wiring added", "2020 columns + gussets + stationary wire spool")
open(P + "render_rev3.py", "w").write(s)
