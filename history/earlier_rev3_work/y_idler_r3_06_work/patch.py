p='build_rev3.py'
s=open(p).read()
a=s.index('# ================= 06 Y right roller yoke')
b=s.index('# ================= 07 stationary 3-sided U table')
s=s[:a]+open('_ld115/build06_new.py').read()+s[b:]
open(p,'w').write(s)
print("patched")
