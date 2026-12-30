
p = "project files"
s = open(p).read()
reps = [
 ("CHEEK_Z0_06 = 21.5     # : both clevis cheeks trimmed up from Z 8.0 to Z 21.5 (1.5 mm clear above bar top Z 20.0)",
  "CHEEK_Z0_06 = 22.0     # : both clevis cheeks trimmed up from Z 8.0 to Z 22.0 (2.0 mm clear above bar top Z 20.0)\nAX_Z_06 = 29.88        #  (): V-slot drop: centered 7.07 wide 608ZZ drops 1.12 into the 9.32 mm V taper, axle 31.0 -> 29.88"),
 ("    - clevis cheeks Z 21.5..49 (no contact with bar_L sides)", "    - clevis cheeks Z 22.0..49 (no contact with bar_L sides); M8 axle bores at Z 29.88 (bearing seated 1.12 into the V-slot)"),
 ("m += box(rl0, RS1, y0, y1, 106, BR_TOP_06)                 # top bridge, 14 mm thick", "m += box(rl0, RS1, y0, y1, 106, BR_TOP_06)                 # top bridge, 12 mm thick"),
 ("m -= cyl_x(M8_06, 311 + o, 349 + o, cy + dy, 31.0)", "m -= cyl_x(M8_06, 311 + o, 349 + o, cy + dy, AX_Z_06)"),
]
for a,b in reps:
    assert s.count(a)==1, a
    s = s.replace(a,b)
open(p,"w").write(s)
q = "project files"
t = open(q).read()
a = t.index('    add("p06", B.build_06()')
b = t.index('    add("utable", B.build_07()')
blk = t[a:b]
nb = blk.replace(", 31.0)", ", B.AX_Z_06)").replace(", 31.0, 6)", ", B.AX_Z_06, 6)")
nb = nb.replace("centered over the T-slot (final X 6.465..13.535, centre X 10.0)", "centered over the V-slot (final X 6.465..13.535, centre X 10.0), seated 1.12 mm into the V-groove, axle Z 29.88")
print(nb)
t = t[:a]+nb+t[b:]
open(q,"w").write(t)
