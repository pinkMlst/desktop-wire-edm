s=open('_bay34.py').read()
lab='''def label(text, cx, cy, size=4.0, h=0.6, z0=PAD_TOP - 0.05):
    from matplotlib.textpath import TextPath
    from matplotlib.font_manager import FontProperties
    tp = TextPath((0, 0), text, size=size, prop=FontProperties(family="DejaVu Sans", weight="bold"))
    polys = tp.to_polygons()
    cs = CrossSection([_ccw([tuple(p) for p in pp]) for pp in polys if len(pp) >= 3], fillrule=FillRule.EvenOdd)
    ext = cs.bounds()
    cs = cs.translate([cx - (ext[0] + ext[2]) / 2, cy - (ext[1] + ext[3]) / 2])
    return Manifold.extrude(cs, h).translate([0, 0, z0])

def bay_base(m):'''
if 'def label(' not in s:
    s=s.replace('def bay_base(m):',lab,1)
if 'label("+12V"' not in s:
    s=s.replace('    # cable entry slot','    m += label("+12V", PX, 363.0)\n    m += label("GND", PX, 405.0)\n    # cable entry slot',1)
open('_bay34.py','w').write(s)
