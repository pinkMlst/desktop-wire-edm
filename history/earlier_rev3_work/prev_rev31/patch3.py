
p='project files'
s=open(p).read()
s=s.replace("box(x0, x1, 271.0, 276.0, 149.5, PL_Z0) + box(x0, x1, 304.0, 309.0, 149.5, PL_Z0)","box(x0, x1, 271.0, 276.0, 149.5, PL_Z0) + box(XC - 16, XC + 16, 304.0, 309.0, 149.5, PL_Z0)")
open(p,'w').write(s)
p='project files'
s=open(p).read()
s=s.replace("XW_MIN, XW_MAX = 70.0, 260.0","XW_MIN, XW_MAX = 70.0, 240.0")
open(p,'w').write(s)
p='project files'
s=open(p).read()
s=s.replace("[XC+20, YW, zt+1.9]","[XC+14, YW, zt+1.9]").replace("[XC+20, YW, 176.0]","[XC+14, YW, 176.0]").replace("[XC+6.3, YW, zt+1.9], [XC+14","[XC+6.3, YW, zt+1.9], [XC+14")
open(p,'w').write(s)
