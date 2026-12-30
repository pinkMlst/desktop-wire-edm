import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/skirt.py').read().split('d = dome')[0])
items=[]
items.append(('elegant dome (loses 19mm2 seat)', dome(d0,188,18,11.38,12)))
for p in [(188,18,23.00,15.42,174.0),(188,18,18.01,16.89,176.0),(188,20,29.88,17.30,174.0),(188,16,16.84,13.53,174.0)]:
    zc,rz,ry,rx,tip=p
    items.append((f'seat-safe zc{zc} rz{rz} ry{ry} rx{rx} tip{tip}', dome(d0,zc,rz,ry,rx,tip)))
crop=([0,1,0],[0,212,0])
fig=plt.figure(figsize=(25,5.2*len(items)))
for i,(lab,m) in enumerate(items):
    ca = seat.intersection(reg(m,188.01)).area
    print(lab, 'contact', round(ca,2), 'removed', round(d0.volume()-m.volume(),1))
    ax=fig.add_subplot(len(items),5,5*i+1); draw(ax, m, 'top', lab, xlim=(134,166), ylim=(177,200), grid=1)
    ax=fig.add_subplot(len(items),5,5*i+2); draw(ax, m, 'side', 'side', xlim=(177,202), ylim=(186,210), grid=1)
    ax=fig.add_subplot(len(items),5,5*i+3, projection='3d'); iso(ax, [(m,'#e0b85a'),(c0,'#2a9d8f')], (150,186,190), 32, 22, -125, 'iso', crop=crop)
    ax=fig.add_subplot(len(items),5,5*i+4, projection='3d'); iso(ax, [(m,'#e0b85a')], (150,188,194), 30, 55, -90, 'from above front', crop=crop)
    ax=fig.add_subplot(len(items),5,5*i+5, projection='3d'); iso(ax, [(m,'#e0b85a')], (150,188,194), 30, 10, -90, 'front low', crop=crop)
plt.tight_layout(); plt.savefig('_rev36b/try6.png', dpi=70)
