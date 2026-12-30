
import re
P = "project files"
s = open(P + "render_rev3.py").read()
i = s.index("fig.suptitle("); j = s.index("\n", i)
s = s[:i] + 'fig.suptitle("Desktop Wire EDM Rev 3.2   |   moving-wire C-frame (X) + stationary U-table (Y)   |   cut envelope %.0f x %.1f x 54 mm   |   2020 columns, rear gussets, stationary wire spool   |   0.000 mm3 overlaps, 0.000 deg plumb" % (XW_MAX - XW_MIN, D_CUT), fontsize=12, x=0.5, y=0.985)' + s[j:]
s = s.replace('loc="upper right", fontsize=7.5, framealpha=0.92)', 'loc="lower right", fontsize=7.5, framealpha=0.92)')
open(P + "render_rev3.py", "w").write(s)
