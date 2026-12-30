
P = "project files"
s = open(P + "elec_rev32.py").read()
def rep(a, b):
    global s
    assert a in s, a[:80]
    s = s.replace(a, b)
rep('LT = dict(t12=(72.0, 114.4), tgate=(84.0, 114.4), tsense=(124.0, 114.4))', 'LT = dict(t12=(77.0, 114.4), tgate=(87.0, 114.4), tsense=(124.0, 114.4))')
rep('PT = dict(tpsu=(229.5, 152.4), tgate=(229.5, 139.4), tres=(229.5, 126.4), tspark=(229.5, 113.4))', 'PT = dict(tpsu=(226.0, 152.4), tgate=(226.0, 139.4), tres=(226.0, 126.4), tspark=(226.0, 113.4))')
rep('trace([(75.75, 122.02), (75.75, 125.5), (97.2, 125.5), (97.2, 126.5)])', 'trace([(80.75, 122.02), (80.75, 125.5), (97.2, 125.5), (97.2, 126.5)])')
rep('trace([(75.75, 116.94), (127.75, 116.94)])', 'trace([(80.75, 116.94), (127.75, 116.94)])')
rep('trace([(99.7, 126.5), (99.7, 120.0), (87.75, 120.0), (87.75, 122.02)])', 'trace([(99.7, 126.5), (99.7, 120.0), (90.75, 120.0), (90.75, 122.02)])')
# power traces: pin X 229.75
s = s.replace("233.25", "229.75")
rep("for z0_ in (127.0, 132.5, 138.0, 143.5, 148.5):\n        hs = hs + bxz(221.0, 226.0, z0_, z0_ + 1.5, 365.0, 389.0)", "for z0_ in (127.0, 132.5, 138.0, 143.5, 148.5):\n        hs = hs + bxz(221.0, 224.5, z0_, z0_ + 1.5, 365.0, 389.0)")
rep("(228.8, 124.5), (228.8, 128.96)", "(225.2, 124.5), (225.2, 128.96)")
rep("trace([(229.75, 160.04), (227.0, 160.04), (227.0, 134.04), (229.75, 134.04)])", "trace([(229.75, 160.04), (225.2, 160.04), (225.2, 134.04), (229.75, 134.04)])")
rep("trace([(229.75, 121.04), (229.0, 121.04), (229.0, 124.5)])", "trace([(229.75, 121.04), (225.2, 121.04), (225.2, 124.5)])")
rep("(228.4, 154.96), (228.4, 141.96)", "(226.6, 154.96), (226.6, 141.96)")
# labels
s = s.replace('("12 V+ / GND in", (75.75,', '("12 V+ / GND in", (80.75,').replace('("Gate + GND out", (87.75,', '("Gate + GND out", (90.75,')
open(P + "elec_rev32.py", "w").write(s)
# ---- scene hook ----
t = open(P + "scene_rev3.py").read()
a = '    S["_meta"] = dict(P_top=P_top, zt=zt, TK=(TK_Y, TK_Z, TK_R))'
assert a in t
hook = '''    import elec_rev32 as E
    IE = "Internal Electronics"
    for dct, kind in ((E.logic_items(), "hw"), (E.power_items(), "hw"), (E.external_items(), "elec")):
        for nm, (man_, col_, lab_) in dct.items():
            add(nm, man_, kind, col_, "", lab_, IE)
    S["_labels"] = E.label_list()
'''
t = t.replace(a, hook + a)
t = t.replace(' ("beam","railX"),("clamp0","cjack0"),("clamp1","cjack1"),', ' ("beam","railX"),("clamp0","cjack0"),("clamp1","cjack1"),("lb_standoffs","p13"),("pb_standoffs","p11"),')
open(P + "scene_rev3.py", "w").write(t)
