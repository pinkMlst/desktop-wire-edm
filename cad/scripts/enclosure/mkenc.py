
import json
live = open('project files').read()
new = json.load(open('project files'))
j0 = live.index('const MESH')
start = live.index('= {', j0) + 2
M, end = json.JSONDecoder().raw_decode(live[start:])
end += start
for k, v in new.items():
    M[k] = v
s = live[:start] + json.dumps(M, separators=(',', ':')) + live[end:]

def rep(old, new_, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:80])
    s = s.replace(old, new_)

rep('type Grp = "base" | "lid" | "logic" | "power" | "uno";', 'type Grp = "base" | "lid" | "bus" | "logic" | "power" | "uno";')
rep('''    if (d.grp === "logic" || d.grp === "power" || d.grp === "uno") P.push({ grp: d.grp, c: d.c || "#888888", m: decodeMesh(d) });''',
    '''    if (d.grp === "logic" || d.grp === "power" || d.grp === "uno") P.push({ grp: d.grp, c: d.c || "#888888", m: decodeMesh(d) });
    if (d.grp === "bus") P.push({ grp: "bus", c: d.c || "#888888", m: decodeMesh(d) });''')
rep('type Show = { boards: boolean; logic: boolean; power: boolean; uno: boolean; edges: boolean };',
    'type Show = { boards: boolean; logic: boolean; power: boolean; uno: boolean; edges: boolean; bus: boolean };')
rep('useState<Show>({ boards: true, logic: true, power: true, uno: true, edges: true });',
    'useState<Show>({ boards: true, logic: true, power: true, uno: true, edges: true, bus: true });')
rep('''        if (pt.grp === "lid" && S.lid === "off") return null;''',
    '''        if (pt.grp === "lid" && S.lid === "off") return null;
        if (pt.grp === "bus") {
          if (S.lid === "off" || !sh.bus) return null;
          return { a: S.shellMode === "translucent" ? 0.85 : 1, dy: shift, wire: false };
        }''')
rep('''              <div style={{ marginTop: 6 }}>{tg("edges", "Feature edges (solid)")}</div>''',
    '''              <div style={{ marginTop: 6 }}>{tg("edges", "Feature edges (solid)")}</div>
              <div style={{ marginTop: 6 }}>{tg("bus", "Busbar studs, ring lugs, nuts (with lid)")}</div>''')
rep('and the +X lid boss moved clear of the Uno barrel jack."',
    'and the +X lid boss moved clear of the Uno barrel jack. The lid now carries the internal +12V / GND stud busbar on the Logic side, shown with M3x10 bolts, 4 ring lugs and a nut per stud."')
rep('''        <Text>The base and lid are the actual r3_17a and r3_17b STL meshes,''',
    '''        <Text>Busbar on the inner face of the lid, Logic bay: +12V stud at X 90.0, Z 124.0 and GND stud at X 90.0, Z 83.0 (41.0 mm apart), dia 12.0 bosses standing 4.4 mm off the lid inner face (boss face Y 377.0). A 2.4 mm insulating divider at Z 103.5 reaches in to Y 370.9. The M3 cap heads sit in dia 6.2 x 4.2 counterbores on the outer face, 1.2 mm recessed under tape. With M3x10 bolts the stud tips end at Y 370.0, 9.7 mm from the Pico (Y 360.3) under the +12V stud and 8.9 mm from the Logic gate terminal (Y 361.1) under the GND stud. Use Lid Off or Exploded, or set the shell to Translucent, to see the busbar; the hardware follows the lid.</Text>
        <Text>The base and lid are the actual r3_17a and r3_17b STL meshes,''')
rep('''            ["Lid screws", "Top band, Z 141.4, X 90 / 147 / 180.6 / 234.2", "4 x M3 into dia 6.0 bosses; +X boss moved to 234.2, 2.7 mm from the Uno barrel jack"],''',
    '''            ["Lid screws", "Top band, Z 141.4, X 90 / 147 / 180.6 / 234.2", "4 x M3 into dia 6.0 bosses; +X boss moved to 234.2, 2.7 mm from the Uno barrel jack"],
            ["Busbar +12V stud", "Lid inner face, Logic bay, X 90.0, Z 124.0", "Boss dia 12.0, face Y 377.0; bore dia 3.3; outer counterbore dia 6.2 x 4.2"],
            ["Busbar GND stud", "Lid inner face, Logic bay, X 90.0, Z 83.0", "Same boss; 41.0 mm centre-to-centre from +12V"],
            ["Insulating divider", "Lid inner face, Z 102.3 to 104.7, X 65.6 to 116.9", "2.4 thick, 10.5 inward from the lid inner face, tip Y 370.9"],
            ["Busbar bolts", "From the outer face, heads recessed under tape", "M3x10 recommended (tip Y 370.0, 1.23 mm spare past 4 lugs + nut); M3x12 tip Y 368.0"],
            ["Partition jumper notches", "Partition A Z 114 to 122, partition B Z 124 to 132", "8 wide, 12 deep (Y 369.4 to 381.4), open to the rim"],''')
open('project files', 'w').write(s)
print(len(s))
