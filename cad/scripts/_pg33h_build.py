import json
L=open("_page_cur.tsx").read().split("\n")
J=json.load(open("viewer_scene.json"))
old=json.loads(L[2].replace("const META: any = ","").rstrip(";"))
print("old keys",list(old.keys()),"wires",old.get("wires"))
meta=J["meta"]
for k in old:
    if k not in meta: meta[k]=old[k]; print("kept key",k,old[k] if k=="wires" else "")
meta["wires"]=[]
L[2]="const META: any = "+json.dumps(meta,separators=(",",":"))+";"
L[3]='const V64 = "'+J["v"]+'";'
L[4]='const I64 = "'+J["i"]+'";'
s="\n".join(L)
a=s.index("Open-air anti-backlash nuts (Rev 3.3g):")
b=s.index("</div>",a)
new=("Open-air anti-backlash nuts (Rev 3.3h, Option A): both 3-piece brass Tr8x2 nuts (22 mm flange, barrel, spring, preload nut, 25 mm stack) hang in open air off the outer face of their tower. "
 "Each tower is now a clean solid L-bracket: a 6 mm wall (r3_05b Z 39 to 58, r3_08e Z 167 to 186) and a solid continuous 3 mm foot, with no lip, split ears, top strap or channels. "
 "Three M3 bolts per axis, at Top, Left and Right on a 16 mm bolt circle, come from behind through clearance holes in the wall into the threaded brass flange, so nothing threads into plastic. "
 "The Left and Right bolt heads sit 0.25 mm above the foot. The centre bore is 9 mm and a matching groove in the top of each foot clears the 8 mm lead screw, leaving a 1.5 mm floor under the groove. "
 "The 6 mm saddle plates of r3_05 and r3_08 are solid, with only the edge trim (Y = cy - 22 on r3_05, X = XC + 22 on r3_08). "
 "The r3_08f right cheek portal roof was raised 0.7 mm so it clears the taller r3_08e by 1.0 mm.")
s=s[:a]+new+s[b:]
open("_page_33h.tsx","w").write(s)
print("written",len(s))
