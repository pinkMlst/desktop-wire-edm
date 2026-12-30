p='cables_rev3.py'; s=open(p).read()
old='nodes=[[RESB[0], RESB[1], Z_LUG, "s"], [RESB[0], RESB[1], 50.0, "s"], [RESB[0], 484.0, 50.0, "s"]'
new='nodes=[[RESB[0], RESB[1], Z_LUG, "s"], [RESB[0], RESB[1], 44.0, "s"], [58.0, RESB[1], 44.0, "s"], [58.0, 484.0, 50.0, "s"]'
assert old in s; s=s.replace(old,new)
old2='nodes=[[-79.0, WYS, WZS, "s"], [-79.0, 430.0, WZS, "s"], [-79.0, 394.2, 25.7, "s"], [-36.2, 394.2, 25.7, "s"]]'
new2='nodes=[[-64.5, 396.0, 12.0, "s"], [-64.5, 394.2, 20.0, "s"], [-36.2, 394.2, 25.7, "s"]]'
assert old2 in s; s=s.replace(old2,new2)
open(p,'w').write(s)
