p='build_prototype_thin_abs.py'
s=open(p).read()
a=s.index('    m -= box(lo_x0 + LIP_T, lo_x1 - LIP_T, yl0, yl1, lo_z0 + LIP_T, IZ1 - 3.0)')
b=s.index('    # 5. insulating divider')
new='''    ring = box(lo_x0 + LIP_T, lo_x1 - LIP_T, yl0, yl1, lo_z0 + LIP_T, lo_z1 - LIP_T) \\
         - box(IX0 + 2.3, IX1 - 2.3, yl0 - 0.1, yl1 + 0.1, IZ0 + 2.3, IZ1 - 2.3)
    m -= ring
'''
s=s[:a]+new+s[b:]
open(p,'w').write(s)
