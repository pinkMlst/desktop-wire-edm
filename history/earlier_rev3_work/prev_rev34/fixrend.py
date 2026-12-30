p="project files"
s=open(p).read()
a='its=[(T(n),c,1) for n,c in (("railY","#868e96"),("carY","#74c0fc"),("p05","#4dabf7"),("p05b","#ff922b"),("screwY","#495057"))+tuple(nutsY)]\nP=render(axs[0,1],its,0.9,0.75'
assert a in s
s=s.replace(a,'its=[(T(n),c,1) for n,c in (("railY","#868e96"),("carY","#74c0fc"),("p05b","#ff922b"),("screwY","#495057"))+tuple(nutsY)]+[(clip(T("p05"),[1,0,0],[22.0,0,0]),"#4dabf7",1)]\nP=render(axs[0,1],its,2.2,0.62')
open(p,"w").write(s); print("ok")
