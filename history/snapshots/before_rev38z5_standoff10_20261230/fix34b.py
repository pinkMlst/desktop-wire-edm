p='build_rev3.py'; s=open(p).read()
old='''        m = fn()
        eng = to_tm(m)
'''
new='''        m = fn()
        if name.startswith(("r3_05_", "r3_05b_")):
            m = m.mirror([1, 0, 0]).translate([300.0, 0, 0])   # Rev 3.4 Option 2: mirrored left-right (scene places it by the same mirror)
        eng = to_tm(m)
'''
assert old in s
s=s.replace(old,new,1)
open(p,'w').write(s)
