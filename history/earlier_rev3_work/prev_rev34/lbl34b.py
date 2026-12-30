s=open('_bay34.py').read()
a=s.index('    cs = CrossSection(')
b=s.index('    ext = cs.bounds()')
s=s[:a]+'''    from shapely.geometry import Polygon
    acc = None
    for pp in polys:
        if len(pp) < 3: continue
        g = Polygon(pp).buffer(0)
        acc = g if acc is None else acc.symmetric_difference(g)
    regs = list(acc.geoms) if hasattr(acc, "geoms") else [acc]
    cont = []
    for g in regs:
        cont.append(_ccw([tuple(p) for p in g.exterior.coords]))
        for h in g.interiors:
            hp = [tuple(p) for p in h.coords]
            cont.append(hp if _ccw(hp) != hp else hp[::-1])
    cs = CrossSection(cont)
'''+s[b:]
s=s.replace('from manifold3d import FillRule\n','')
open('_bay34.py','w').write(s)
