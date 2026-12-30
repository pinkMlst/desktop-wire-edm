import json
P=open("_page_cur.tsx").read().split("\n")
for i in range(6): print(i+1, P[i][:100], len(P[i]))
J=json.load(open("viewer_scene.json"))
print([it["n"] for it in J["meta"]["items"] if "nbolt" in it["n"]])
print("wires" in J["meta"], J["meta"].get("wires"))
old=eval(P[2].replace("const META: any = ","").rstrip(";"))
print("old items",len(old["items"]),"wires",old.get("wires"))
print([it["n"] for it in old["items"] if "nbolt" in it["n"]])
