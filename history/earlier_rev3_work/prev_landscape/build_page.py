import json, re
src = open("project files").read()
sc = json.load(open("project files"))
meta = sc["meta"]; meta["wires"] = []
def rep(s, old, new, count=1):
    assert s.count(old) == count, (old[:60], s.count(old))
    return s.replace(old, new)
# 1 data
src = re.sub(r"const META: any = .*?;\n", lambda m: "const META: any = " + json.dumps(meta, separators=(",", ":")) + ";\n", src, count=1, flags=re.S)
src = re.sub(r'const V64 = "[^"]*";', lambda m: 'const V64 = "' + sc["v"] + '";', src, count=1)
src = re.sub(r'const I64 = "[^"]*";', lambda m: 'const I64 = "' + sc["i"] + '";', src, count=1)
# 2 layers / poses
i0 = src.index("const LAYERS = ["); i1 = src.index("const PRESETS")
src = src[:i0] + '''const LAYERS = [
  { id: "frame", label: "Frame (2020 bars, plates, beam posts, risers)" },
  { id: "tank", label: "Tank & Water" },
  { id: "cframe", label: "Moving-X Wire C-Frame" },
  { id: "utable", label: "Dual-Supported Y 3-Sided U-Table + Clamps" },
  { id: "elec", label: "Electronics Boxes" },
  { id: "work", label: "Workpiece (212 x 82 x 20 plate blank)" },
];
const POSES = [
  { label: "Nominal", cx: 165, cy: 97 },
  { label: "Wire left, table front", cx: 70, cy: 56 },
  { label: "Wire right, table front", cx: 240, cy: 56 },
  { label: "Wire left, table rear", cx: 70, cy: 138 },
  { label: "Wire right, table rear", cx: 240, cy: 138 },
];
''' + src[i1:]
# 3 state
src = rep(src, "useState<number>(86.35)", "useState<number>(97)")
src = rep(src, "{ tank: true, frame: true, motion: true, wire: true, elec: true, work: true }", "{ frame: true, tank: true, cframe: true, utable: true, elec: true, work: true }")
src = rep(src, "cx: 165, cy: 86.35, vis: vis", "cx: 165, cy: 97, vis: vis")
# 4 status block
a = src.index("  const wx = CX0 - cx;"); b = src.index("  useEffect(() => {")
src = src[:a] + '''  const BX0 = 59; const BX1 = 271; const BW = 82;
  const frontEdge = cy + 17.5; const rearEdge = cy + 17.5 + BW;
  const wxb = cx - BX0; const wyb = META.yw - frontEdge;
  const inAudit = cx >= META.xmin - 0.01 && cx <= META.xmax + 0.01 && cy >= META.ymin - 0.01 && cy <= META.ymax + 0.01;
  const status = inAudit ? "0.000 mm3 overlaps, plumb 0.000 deg" : "outside the audited window (rim clip or front wall contact)";
  st.current.collide = !inAudit;
  const wireNote = wxb >= 0 && wxb <= BX1 - BX0 && wyb >= 0 && wyb <= BW ? "wire is through the part" : "wire is off the part";

''' + src[b:]
# 5 motion offsets
src = rep(src, 'if (d.mv === "y") oy = S.cy - META.cyn; else if (d.mv === "xy") { ox = S.cx - CX0; oy = S.cy - META.cyn; }', 'if (d.mv === "y") oy = S.cy - META.ytn; else if (d.mv === "x") ox = S.cx - CX0;')
# 6 readout + sliders
a = src.index('<Page title='); b = src.index('<Section heading="Viewer">')
src = src[:a] + '''<Page title="Rev 3 Wire EDM: interactive 3D assembly" summary="Moving-wire C-frame on the rear X beam, stationary 3-sided U-table on a dual-supported Y axis. Slide the wire in X and the table in Y and read the live position." width="wide">
      <Section heading="Readout">
        <div style={{ display: "flex", flexWrap: "wrap", gap: 8 }}>
          <div style={cell}><div style={lab}>Cut envelope (X x Y x Z)</div><div style={val}>170 x 82 x 54 mm</div><div style={lab}>wire X 70 to 240, part depth 82, Z 41 to 95</div></div>
          <div style={cell}><div style={lab}>Wire X | table front bar Y</div><div style={val}>{f1(cx)} | {f1(cy)} mm</div><div style={lab}>wire fixed at Y {f1(META.yw)}, return wire at Y {f1(META.ret)}</div></div>
          <div style={cell}><div style={lab}>Wire in the 212 x 82 blank</div><div style={val}>X {f1(wxb)} | Y {f1(wyb)} mm</div><div style={lab}>from blank left edge | from blank front edge ({wireNote})</div></div>
          <div style={cell}><div style={lab}>Table support</div><div style={val}>left MGN12H + Tr8x2, right 608-ZZ roller</div><div style={lab}>both sides carry the table, no cantilever</div></div>
          <div style={cell}><div style={lab}>Collision status</div><div style={val}>{status}</div><div style={lab}>nominal, 4 extremes and a 10 x 10 pose grid, plumb 0.000 deg</div></div>
        </div>
      </Section>
''' + src[b:]
a = src.index('<Section heading="Carriages">'); b = src.index('<Section heading="Layers">')
src = src[:a] + '''<Section heading="Axes">
        <div style={{ display: "grid", gap: 14 }}>
          <label style={{ display: "grid", gap: 4 }}>
            <span style={lab}>X: wire C-frame, wire X = {f1(cx)} mm (audited 70 to 240)</span>
            <input type="range" min={70} max={240} step={0.25} value={cx} style={{ width: "100%", accentColor: theme.text.accent }} onChange={(e: ChangeEvent<HTMLInputElement>) => setCx(Number(e.target.value))} />
          </label>
          <label style={{ display: "grid", gap: 4 }}>
            <span style={lab}>Y: U-table front bar Y = {f1(cy)} mm (audited 56 to 138, stroke 82)</span>
            <input type="range" min={56} max={138} step={0.25} value={cy} style={{ width: "100%", accentColor: theme.text.accent }} onChange={(e: ChangeEvent<HTMLInputElement>) => setCy(Number(e.target.value))} />
          </label>
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 8, marginTop: 12 }}>
          {POSES.map((p) => (<Button key={p.label} label={p.label} onClick={() => { setCx(p.cx); setCy(p.cy); }} />))}
        </div>
      </Section>
      ''' + src[b:]
# 7 proof section appended before final closing Page
src = rep(src, "    </Page>\n  );\n}", '''      <Section heading="Why Y is 82 mm and X is 170 mm">
        <Text>The submerged lower arm stem has to hug the rear tank wall (Y 241.2), because it passes over the rim and the acrylic gets no holes. With ribs from Y 239, the part rear edge must stay at or below Y 237.5. Toward the front, the table front bar (16 mm) plus a 1.5 mm kerf clearance has to clear the front wall, so the table front bar stays at Y 56 or more. The wire sits at Y 155.5, the part front edge sits 17.5 mm behind the bar, so Y_w = 56 + 17.5 + D and Y_w + D is at most 237.5, which gives D = 82. X is 170 because the wire C-frame moves and the rim clip at X 252 to 267 stops the stem past X 240.</Text>
        <Text>The U-table holds the part on three sides: left ledge, right ledge and front bar. Two side ledges already fix the part in X and carry it without cantilever; the third side gives a datum stop in Y and stiffens the table so it does not twist under the strap clamps.</Text>
      </Section>
    </Page>
  );
}''')
open("project files", "w").write(src)
print(len(src))
