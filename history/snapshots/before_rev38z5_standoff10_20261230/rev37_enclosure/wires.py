import numpy as np, json
YT_NOM=98.75
ports = {
 'xstep': np.array([70.0, 372.0, 148.0]),
 'ystep': np.array([240.0, 372.0, 124.0]),
 'xhar': np.array([150.0, 372.0, 148.0]),
 'noz': np.array([147.0, 372.0, 62.0]),
 'wp': np.array([124.0, 372.0, 62.0]),
}
# targets nominal
Xmot = np.array([-46.3, 330.0, 173.0])
Ymot = np.array([290.0, 400.3, 45.0])
Take = np.array([118.6, 280.0, 232.0])
Noz = np.array([150.0, 170.0, 104.0])
Wp = np.array([231.3, YT_NOM+7.0, 71.0])

def dist(a,b): return float(np.linalg.norm(a-b))
xs=np.linspace(-70,70,141); ys=np.linspace(-53.75,53.75,87)
def sweep(port, target, move):
    vals=[]
    for dx in xs:
        for dy in ys:
            t=target.copy()
            if move=='x': t[0]+=dx
            if move=='y': t[1]+=dy
            vals.append((dist(port,t), dx, dy))
    vals.sort()
    return vals[0], vals[-1], dist(port, target)
for name, port, tgt, mv in [
 ('X stepper','xstep',Xmot,''),
 ('Y stepper','ystep',Ymot,''),
 ('take-up','xhar',Take,'x'),
 ('nozzle -','noz',Noz,'x'),
 ('workpiece +','wp',Wp,'y'),
]:
    mn,mx,nom=sweep(ports[port], tgt, mv)
    print(f"{name}: nominal {nom:.1f}  min {mn[0]:.1f} at dx {mn[1]:.1f} dy {mn[2]:.1f}  max {mx[0]:.1f} at dx {mx[1]:.1f} dy {mx[2]:.1f}")
print('wp nominal y', YT_NOM+7)
