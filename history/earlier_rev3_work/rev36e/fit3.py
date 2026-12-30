import numpy as np
K = 17.15/12

def zcurve(xoff, a, h, c):
    xoff = np.abs(xoff)
    if xoff > a: return np.nan
    return h + (c-h)*np.sqrt(max(1-(xoff/a)**2, 0))

# nose: vertical wall above slot roof and bore top, for x inside, excluding outer 0.0
print('nose vertical walls')
for h in [188, 190, 192, 194, 196, 198, 200]:
  for c in [205.15, 206.5, 208, 210, 212, 214]:
    worst = 1e9; wp=None
    for x in np.linspace(138.0, 146.2, 40):
        ztop = zcurve(x-150, 12.0, h, c)
        w = ztop - 194.8
        if w < worst: worst=w; wp=('roof', round(x,2), round(ztop,2))
    for x in np.linspace(141.35, 144.65, 10):
        ztop = zcurve(x-150, 12.0, h, c)
        w = ztop - 199.0
        if w < worst: worst=w; wp=('bore', round(x,2), round(ztop,2))
    if worst >= 2.0:
        print(f'  h {h} c {c} minvert {worst:.2f} {wp}')

print('rear vertical walls above top slot roof 220.9, x 126..137.2')
for h in [188, 200, 210, 216, 220, 222, 223]:
  for c in [216.6, 220, 222.3, 224, 226, 227.95]:
    if c < h: continue
    worst=1e9; wp=None
    for x in np.linspace(126.0, 137.2, 40):
        ztop = zcurve(x-150, 24.0, h, c)
        w = ztop - 220.9
        if w < worst: worst=w; wp=(round(x,2), round(float(ztop),2))
    print(f'  h {h} c {c} minvert {worst:.2f} {wp}')
