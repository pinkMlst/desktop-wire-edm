import json
src=open("_page_34.tsx").read()
sc=json.load(open("viewer_scene.json"))
lines=src.split("\n")
i=[k for k,l in enumerate(lines) if l.startswith("const META")][0]
assert lines[i+1].startswith("const V64") and lines[i+2].startswith("const I64")
sc["meta"]["wires"]=[]
lines[i]="const META: any = "+json.dumps(sc["meta"],separators=(",",":"))+";"
lines[i+1]='const V64 = "'+sc["v"]+'";'
lines[i+2]='const I64 = "'+sc["i"]+'";'
src="\n".join(lines)
src=src.replace("Rev 3.4 Wire EDM: interactive 3D assembly","Rev 3.5 Wire EDM: interactive 3D assembly")
open("_page_35.tsx","w").write(src)
print(src.count("Rev 3.5 Wire EDM"))
