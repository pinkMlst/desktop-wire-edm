import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/skirt.py').read().split('d = dome')[0])
c0area = seat.intersection(reg(d0,188.01)).area
items=[('elegant ry11.38 rx12', dome(d0,188,18,11.38,12))]
for p in [(188,18,9.5,12,179.5),(188,18,9,12,179.5),(188,16,7.08,12,179.5),(188,20,10,12,179.5),(188,22,10,12,179.5),(190,20,10,12,179.5)]:
    items.append((str(p), dome(d0,*p)))
crop=([0,1,0],[0,212,0])
fig=plt.figure(figsize=(25,5.2*len(items)))
for i,(lab,m) in enumerate(items):
    ca = seat.intersection(reg(m,188.01)).area
    print(lab, 'contact', round(ca,2), 'removed', round(d0.volume()-m.volume(),1))
    ax=fig.add_subplot(len(items),5,5*i+1); draw(ax, m, 'top', lab, xlim=(134,166), ylim=(177,200), grid=1)
    ax=fig.add_subplot(len(items),5,5*i+2); draw(ax, m, 'side', 'side', xlim=(177,202), ylim=(186,210), grid=1)
    ax=fig.add_subplot(len(items),5,5*i+3, projection='3d'); iso(ax, [(m,'#e0b85a'),(c0,'#2a9d8f')], (150,186,190), 32, 22, -125, 'iso', crop=crop)
    ax=fig.add_subplot(len(items),5,5*i+4, projection='3d'); iso(ax, [(m,'#e0b85a')], (150,188,194), 30, 55, -90, 'from above front', crop=crop)
    ax=fig.add_subplot(len(items),5,5*i+5); draw(ax, m, 'front', 'front', xlim=(134,166), ylim=(186,208), grid=1)
plt.tight_layout(); plt.savefig('_rev36b/try8.png', dpi=70)
