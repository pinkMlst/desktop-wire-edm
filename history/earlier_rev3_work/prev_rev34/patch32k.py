
P = "project files"
s = open(P + "cables_rev3.py").read()
def rep(a, b):
    global s
    assert a in s, a[:70]
    s = s.replace(a, b)
# helpers
rep("def yc_z(Z, e):", '''def exit_x(e, Z, Yup, Xup=254.0):
    """slot mouth on the +X end of the Power box, then straight out along the slot line to the lane at Xup, then up to Yup"""
    return [[251.4, yc_x(251.4, e), Z, "s"], [Xup, yc_x(Xup, e), Z, "s"], [Xup, Yup, Z, "s"]]
def exit_z(e, X, Yup, Zx=177.2):
    """slot mouth on the +Z end of the Logic box, then along the slot line to Zx, then up in Y to Yup"""
    return [[X, yc_z(174.8, e), 174.8, "s"], [X, yc_z(Zx, e), Zx, "s"], [X, Yup, Zx, "s"]]
def yc_z(Z, e):''')
# spark
rep('[251.4, yc_x(251.4, e_sp), 119.25, "s"], [254.5, 368.4, 119.25, "s"], [276.0', '] + exit_x(e_sp, 119.25, 368.4) + [[276.0')
rep('[236.5, YP, 119.25, "s"], [240.6, yc_x(240.6, e_sp), 119.25, "s"], ] +', '[236.5, YP, 119.25, "s"], [240.6, yc_x(240.6, e_sp), 119.25, "s"]] +')
# res
rep('[251.4, yc_x(251.4, e_rs), 131.75, "s"], [254.0, 373.0, 131.75, "s"], [254.0, 373.0, 94.0, "s"]]))', ']  + exit_x(e_rs, 131.75, 373.0) + [[254.0, 373.0, 94.0, "s"]]))')
# psu
rep('[251.4, yc_x(251.4, e_ps), 156.75, "s"], [254.5, 368.4, 156.75, "s"], [258.0, 368.4, 156.75, "s"]', ']  + exit_x(e_ps, 156.75, 368.4) + [[258.0, 368.4, 156.75, "s"]')
open(P + "cables_rev3.py", "w").write(s)
