
import sys
sys.path.insert(0, "project files")
src = open("figure_ld114.py").read()
src = src.replace('fig.savefig(E.OUTD + "unified_enclosure_detailed.png", dpi=100)', 'DBG = (ax, px)')
g = {}
exec(compile(src, "figure_ld114.py", "exec"), g)
ax, px = g["DBG"]
for p in [(90, 382, 124), (90, 370.0, 124), (90, 370.9, 103.5), (90, 360.3, 110), (90, 384.2, 124), (90, 340, 105)]:
    print(p, [round(float(v),1) for v in px(p)])
print(ax.get_position())
