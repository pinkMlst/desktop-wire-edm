import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/skirt.py').read().split('d = dome')[0])
items=[('before', d0)]
for p in [(188,17.15,9.5,12,179.5),(188,16.92,9.0,12,179.5),(188,17.15,9.5,12.5,179.5)]:
    items.append((str(p), dome(d0,*p)))
crop=([0,1,0],[0,212,0])
fig=plt.figure(figsize=(24,6*len(items)))
for i,(lab,m) in enumerate(items):
    ax=fig.add_subplot(len(items),4,4*i+1); draw(ax, m, 'top', lab, xlim=(134,166), ylim=(177,200), grid=1)
    ax=fig.add_subplot(len(items),4,4*i+2); draw(ax, m, 'side', 'side', xlim=(177,200), ylim=(186,210), grid=1)
    ax=fig.add_subplot(len(items),4,4*i+3, projection='3d'); iso(ax, [(m,'#e0b85a'),(c0,'#2a9d8f')], (150,186,190), 34, 25, -120, 'iso', crop=crop)
    ax=fig.add_subplot(len(items),4,4*i+4, projection='3d'); iso(ax, [(m,'#e0b85a'),(c0,'#2a9d8f')], (150,186,190), 34, 12, -60, 'iso right', crop=crop)
plt.tight_layout(); plt.savefig('_rev36b/try11.png', dpi=80)
