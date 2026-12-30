D="project files"
p=D+"scene_rev3.py"; s=open(p).read()
old_take=s[s.index('    add("motor_take"'):s.index('    # wires\n')]
new_take='''    import takeup34 as TK
    for nm, (man_, kind_, col_, lab_) in TK.items().items():
        add(nm, man_, kind_, col_, "x", lab_, G)
'''
s=s.replace(old_take,new_take)
s=s.replace('''    S["_meta"] = dict(P_top=P_top, zt=zt, TK=(TK_Y, TK_Z, TK_R))
    return S''','''    S["_meta"] = dict(P_top=P_top, zt=zt, TK=(TK_Y, TK_Z, TK_R))
    relocate_y_rev34(S)
    return S

# ---- Rev 3.4 Option 2: Y axis on bar_R, Y motor at rear-right ----
Y_STATIC_34 = ("railY", "p03_Y", "bolts_03y", "tnuts_03y", "p04_Y", "motY", "shaftY", "coupY", "screwY", "brgY")
Y_ENDS_34 = ("p03_Y", "bolts_03y", "tnuts_03y", "motY", "shaftY", "coupY", "p04_Y", "brgY")
def relocate_y_rev34(S):
    for n, it in S.items():
        if n.startswith("_"): continue
        if it.grp == "y" or n in Y_STATIC_34:
            it.man = it.man.mirror([1, 0, 0]).translate([300.0, 0.0, 0.0])
    for n in Y_ENDS_34:   # mirror X then mirror Y == 180 deg rotation about Z through (150, 170)
        S[n].man = S[n].man.mirror([0, 1, 0]).translate([0.0, 340.0, 0.0])
    S["p03_Y"].label = "r3_03y Y motor L-corner bracket (bar_R + bar_Rr, rear-right, 4 x M3)"
    S["p04_Y"].label = "r3_04y Y front end block (front-right, trimmed 04)"
    S["p05"].label = "r3_05 riser + bridge on bar_R (mirrored left-right, Rev 3.4)"
    S["p06"].label = "r3_06 roller yoke + riser + bridge on bar_L (moved across, same part)"
''')
open(p,"w").write(s)
