import json
src=open("_page_33h.tsx").read()
sc=json.load(open("viewer_scene.json"))
lines=src.split("\n")
i=[k for k,l in enumerate(lines) if l.startswith("const META")][0]
assert lines[i+1].startswith("const V64") and lines[i+2].startswith("const I64")
sc["meta"]["wires"]=[]
lines[i]="const META: any = "+json.dumps(sc["meta"],separators=(",",":"))+";"
lines[i+1]='const V64 = "'+sc["v"]+'";'
lines[i+2]='const I64 = "'+sc["i"]+'";'
src="\n".join(lines)
src=src.replace("Rev 3.3h","Rev 3.4")
open("_page_34.tsx","w").write(src)
names=[it.get("n") for it in sc["meta"]["items"]]
print("p16" in names, len(names), src.count("Rev 3.4"))
