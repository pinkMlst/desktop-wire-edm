
P = "project files"
s = open(P).read()
a = 'axp.annotate("supply wire: spool -> F1 -> run along Y %.0f -> F2 (on C-frame)" % Y_RUN, xy=(200, Y_RUN), xytext=(318, 382), fontsize=8'
assert a in s
s = s.replace(a, 'axp.annotate("supply wire: spool -> F1 -> run\nalong Y %.0f -> F2 (on C-frame)" % Y_RUN, xy=(200, Y_RUN), xytext=(322, 372), fontsize=7.5'.replace("\n", "\\n"))
b = 'clear of stem 11.3, left riser 16.7 mm\\noverlaps blank footprint only above Z 88", xy=(56, 262), xytext=(-57, 195), fontsize=8'
assert b in s
s = s.replace(b, 'clear of stem 11.3,\\nleft riser 16.7 mm\\noverlaps blank footprint only above Z 88", xy=(56, 262), xytext=(-66, 200), fontsize=7')
s = s.replace('        if c["n"].startswith("st_"): continue', '        if c["n"].startswith("st_"): continue\n        if ix == 1 and iy == 2 and c["n"] in ("mot_y", "v12_pump"): continue')
open(P, "w").write(s)
