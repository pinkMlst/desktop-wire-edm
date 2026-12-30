import sys; sys.path.insert(0,"project files"); sys.path.insert(0,"project files")
exec(open('_rev36b/c08.py').read().split('hexp = reg')[0])
cs=[('original',c0),('rx10 ry8',nose(c0,10,8)),('rx12 ry8',nose(c0,12,8)),('rx13 ry8',nose(c0,13,8)),('rx12 ry6',nose(c0,12,6))]
fig=plt.figure(figsize=(25,10))
for i,(lab,c) in enumerate(cs):
    ax=fig.add_subplot(2,5,i+1); draw(ax, c, 'top', lab+' top', xlim=(138,162), ylim=(162,192), grid=1)
    ax=fig.add_subplot(2,5,5+i+1,projection='3d'); iso(ax, [(c,'#2a9d8f')], (150,176,100), 26, -25, -110, lab+' boss below')
plt.tight_layout(); plt.savefig('_rev36b/c08c.png', dpi=75)
