
P = "project files"
s = open(P + "render_rev3.py").read()
def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b, 1)
rep('xytext=(20, 222), fontsize=8, color="#7c2d12"', 'xytext=(-62, 212), fontsize=8, color="#7c2d12"')
rep('axs.text(122, 190, "wire C-frame (moves in X)"', 'axs.text(-62, 176, "wire C-frame (moves in X)"')
rep('xytext=(120, 232), fontsize=8, color="#c2410c"', 'xytext=(318, 382), fontsize=8, color="#c2410c"')
open(P + "render_rev3.py", "w").write(s)
f = open(P + "audit_final.py").read()
f = f.replace('json.dump(dict(cable_audits=', 'wire = json.load(open("project files"))\njson.dump(dict(wire_audit=wire, cable_audits=', 1)
open(P + "audit_final.py", "w").write(f)
