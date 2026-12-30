p="build_rev3.py"; s=open(p).read()
old="m -= prism_xy([(124.0, 250.3), (135.8, 250.3), (130.0, 244.5), (124.0, 244.5)], 187.0, 229.0)"
assert old in s
s=s.replace(old,"m -= Manifold.extrude(CrossSection([_ccw([(124.0, 250.3), (135.8, 250.3), (130.0, 244.5), (124.0, 244.5)])]), 42.0).translate([0, 0, 187.0])")
open(p,"w").write(s); print("ok")
