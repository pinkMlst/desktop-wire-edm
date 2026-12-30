import json, re
src = open("project files").read()
sc = json.load(open("project files"))
meta = sc["meta"]; meta["wires"] = []
import sys; sys.path.insert(0, "project files")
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
  { id: "work", label: "Workpiece (170.6 x 107.5 x 20 plate blank)" },
];
const POSES = [
  { label: "Nominal", cx: 150, cy: 98.75 },
  { label: "Wire left, table front", cx: 74, cy: 45 },
  { label: "Wire right, table front", cx: 223, cy: 45 },
  { label: "Wire left, table rear", cx: 74, cy: 152.5 },
  { label: "Wire right, table rear", cx: 223, cy: 152.5 },
];
''' + src[i1:]
# 3 state
src = rep(src, "useState<number>(86.35)", "useState<number>(98.75)")
src = rep(src, "{ tank: true, frame: true, motion: true, wire: true, elec: true, work: true }", "{ frame: true, tank: true, cframe: true, utable: true, elec: true, work: true }")
src = rep(src, "cx: 165, cy: 86.35, vis: vis", "cx: 150, cy: 98.75, vis: vis")
# 4 status block
a = src.index("  const wx = CX0 - cx;"); b = src.index("  useEffect(() => {")
src = src[:a] + '''  const BX0 = 64.7; const BX1 = 235.3; const BW = 107.5;
  const frontEdge = cy + 17.5; const rearEdge = cy + 17.5 + BW;
  const wxb = cx - BX0; const wyb = META.yw - frontEdge;
  const inAudit = cx >= META.xmin - 0.01 && cx <= META.xmax + 0.01 && cy >= META.ymin - 0.01 && cy <= META.ymax + 0.01;
  const status = inAudit ? "0.000 mm3 overlaps, plumb 0.000 deg" : "outside the audited window (stem, riser or front wall contact)";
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
          <div style={cell}><div style={lab}>Cut envelope (X x Y x Z)</div><div style={val}>149 x 107.5 x 54 mm</div><div style={lab}>wire X 74 to 223, part depth 107.5, Z 41 to 95 (round stators up to about 107 mm OD)</div></div>
          <div style={cell}><div style={lab}>Wire X | table front bar Y</div><div style={val}>{f1(cx)} | {f1(cy)} mm</div><div style={lab}>wire fixed at Y {f1(META.yw)}, return wire at Y {f1(META.ret)}</div></div>
          <div style={cell}><div style={lab}>Wire in the 170.6 x 107.5 blank</div><div style={val}>X {f1(wxb)} | Y {f1(wyb)} mm</div><div style={lab}>from blank left edge | from blank front edge ({wireNote})</div></div>
          <div style={cell}><div style={lab}>Table support</div><div style={val}>right r3_05 on MGN12H + Tr8x2 only</div><div style={lab}>left idler r3_06 removed; U-table cantilevers from the driven side</div></div>
          <div style={cell}><div style={lab}>Collision status</div><div style={val}>{status}</div><div style={lab}>nominal, 4 extremes and a 10 x 10 pose grid, plumb 0.000 deg</div></div>
          <div style={cell}><div style={lab}>Hose clip (tank turned CCW)</div><div style={val}>X 55.6 to 68.4, Y 253 to 268, Z 88 to 100</div><div style={lab}>5.6 mm outside the wire X range, 11.3 mm from the stem, 16.7 mm from the left riser</div></div>
        </div>
      </Section>
''' + src[b:]
a = src.index('<Section heading="Carriages">'); b = src.index('<Section heading="Layers">')
src = src[:a] + '''<Section heading="Axes">
        <div style={{ display: "grid", gap: 14 }}>
          <label style={{ display: "grid", gap: 4 }}>
            <span style={lab}>X: wire C-frame, wire X = {f1(cx)} mm (audited 74 to 223)</span>
            <input type="range" min={74} max={223} step={0.25} value={cx} style={{ width: "100%", accentColor: theme.text.accent }} onChange={(e: ChangeEvent<HTMLInputElement>) => setCx(Number(e.target.value))} />
          </label>
          <label style={{ display: "grid", gap: 4 }}>
            <span style={lab}>Y: U-table front bar Y = {f1(cy)} mm (audited 45 to 152.5, stroke 107.5)</span>
            <input type="range" min={45} max={152.5} step={0.25} value={cy} style={{ width: "100%", accentColor: theme.text.accent }} onChange={(e: ChangeEvent<HTMLInputElement>) => setCy(Number(e.target.value))} />
          </label>
        </div>
        <div style={{ display: "flex", flexWrap: "wrap", gap: 8, marginTop: 12 }}>
          {POSES.map((p) => (<Button key={p.label} label={p.label} onClick={() => { setCx(p.cx); setCy(p.cy); }} />))}
        </div>
      </Section>
      ''' + src[b:]
# 7 proof section appended before final closing Page
src = src.replace("const CX0 = 165;", "const CX0 = 150;").replace("useState<number>(165)", "useState<number>(150)").replace("tgt: [165, 150, 95]", "tgt: [150, 200, 95]").replace("dist: 780", "dist: 900").replace("dist: 760", "dist: 900").replace("bx(42, 288, 54.4, 249.6, 0.6, 90)", "bx(53.2, 246.8, 43.2, 288.4, 0.6, 90)")
src = rep(src, "    </Page>\n  );\n}", '''      <Section heading="Why Y is 107.5 mm and X is 149 mm">
        <Text>The tank is turned to portrait. The submerged lower arm stem hugs the rear tank wall, so the rear edge of the part must stay 3.7 mm short of the stem return wire at Y 281.2. At the front, the table front bar (16 mm) plus 1.5 mm has to clear the front wall, so the bar stays at Y 45 or more. With the part edge 17.5 mm behind the bar, the depth is D = (281.2 - 3.7 - 17.5 - 45) / 2 = 107.5 mm, with the wire at Y 170.</Text>
        <Text>X is 149 mm because the wire C-frame is limited on the left by the nozzle holder meeting the left riser (wire X 74) and on the right by the black wire lead meeting the right riser bridge (wire X 223). The hose clip sits at X 55.6 to 68.4 on the rear skirt of the rim, outside that range, so it does not limit travel in either axis.</Text>
        <Text>The U-table holds the part on three sides: left ledge, right ledge and front bar. Two side ledges fix the part in X and carry it without cantilever; the front bar is a datum stop in Y and keeps the table from twisting under the strap clamps.</Text>
      </Section>
    </Page>
  );
}''')
import page_patch31
src = page_patch31.apply(src)
import page_patch32
src = page_patch32.apply(src)
open("project files", "w").write(src)
print(len(src))
