s=open("project files").read()
a="    for xx in (10.0 - 5.6569, 10.0 + 5.6569):\n        m -= box(xx - 3.2, xx + 3.2, cy - 16.0, cy - 3.5, 36.2, 39.1)"
assert a in s
s=s.replace(a,"    m -= prism_yz([(cy - 16.0, 33.99), (cy - 16.0, 39.01), (cy - 10.9, 39.01)], -1.6, 21.6)   # 45 deg ramp closing the lip pocket along the print direction (+Y)\n"+a+"\n        m -= prism_yz([(cy - 3.5, 36.19), (cy - 3.5, 39.01), (cy - 0.6, 39.01)], xx - 3.2, xx + 3.2)   # 45 deg ramp closing the channel")
open("project files","w").write(s)
print("ok")
