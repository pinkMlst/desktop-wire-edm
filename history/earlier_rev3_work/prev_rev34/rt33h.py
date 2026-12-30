s=open("build_rev3.py").read()
a="        m -= tear_z(M3, 38, 43, xx, cy - 10, 1.0, 0.0)   # horizontal in print, teardrop toward +X\n"
assert s.count(a)==1
b="        if xx == 0.0:\n            m -= tear_z(M3, 38, 43, xx, cy - 10, 1.0, 0.0)   # horizontal in print, teardrop toward +X\n        else:\n            m -= cyl_z(M3, 38, 43, xx, cy - 10)   # round: a +X teardrop tip (2.40 from centre) would break through the X 22.3 outer face (only 0.6 mm wall)\n"
s=s.replace(a,b); open("build_rev3.py","w").write(s); print("ok")
