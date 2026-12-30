
s = open('project files').read()
old = '''  b.push({ x0: 59.7, x1: 62.8, y0: 349.0, y1: ENC.y1, z0: 129.8, z1: 143.8, color: "#2f9e44", grp: "", alpha: 0.9, label: "Pico micro-USB cutout" });
  return b;'''
assert s.count(old) == 1
new = '''  b.push({ x0: 59.7, x1: 62.8, y0: 349.0, y1: ENC.y1, z0: 129.8, z1: 143.8, color: "#2f9e44", grp: "", alpha: 0.9, label: "Pico micro-USB cutout" });
  // : internal lid busbar on the Logic side (boxes stand in for the round bosses), drawn with the lid
  if (lid) {
    for (const z of [124.0, 83.0]) {
      b.push({ x0: 84.0, x1: 96.0, y0: 377.0, y1: 381.4, z0: z - 6.0, z1: z + 6.0, color: "#c98a4b", grp: "", alpha: 0.95 });
      b.push({ x0: 88.5, x1: 91.5, y0: 370.0, y1: 380.0, z0: z - 1.5, z1: z + 1.5, color: "#868e96", grp: "", alpha: 1 });
      b.push({ x0: 86.7, x1: 93.3, y0: 373.48, y1: 377.0, z0: z - 3.3, z1: z + 3.3, color: z > 100 ? "#d9480f" : "#343a40", grp: "", alpha: 1 });
      b.push({ x0: 87.25, x1: 92.75, y0: 371.23, y1: 373.48, z0: z - 2.75, z1: z + 2.75, color: "#adb5bd", grp: "", alpha: 1 });
    }
    b.push({ x0: 65.6, x1: 116.9, y0: 370.9, y1: 381.4, z0: 102.3, z1: 104.7, color: "#c98a4b", grp: "", alpha: 0.95, label: "Lid busbar divider" });
  }
  return b;'''
s = s.replace(old, new)
old2 = "The USB-B cutout"
i = s.index("<Text>Columns are drawn")
j = s.index("</Text>", i)
s = s[:j] + " The lid carries the internal +12V / GND stud busbar on the Logic side (+12V at X 90, Z 124; GND at X 90, Z 83), drawn as boxes with the lid: dia 12 bosses from Y 377.0 to the lid inner face, M3x10 studs ending at Y 370.0, and the insulating divider reaching in to Y 370.9." + s[j:]
open('project files', 'w').write(s)
print('ok')
