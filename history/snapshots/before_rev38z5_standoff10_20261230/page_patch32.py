# Rev 3.2 additions applied on top of the Rev 3.1 page (after page_patch31)
import re
def apply(src):
    def rep(s_, a, b, count=1):
        assert s_.count(a) == count, (a[:80], s_.count(a))
        return s_.replace(a, b)
    # decode offset
    src = rep(src, "vq[o] * 0.01 - 100, vq[o + 1] * 0.01 - 100, vq[o + 2] * 0.01 - 100", "vq[o] * 0.01 - 130, vq[o + 1] * 0.01 - 130, vq[o + 2] * 0.01 - 130")
    # layers
    i0 = src.index("const LAYERS = ["); i1 = src.index("const POSES")
    src = src[:i0] + '''const LAYERS = [
  { id: "frame", label: "Frame (2020 bars and columns, plates, gussets, risers)" },
  { id: "supply", label: "Stationary wire supply (spool, shelf, F1 pulley, supply wire)" },
  { id: "tank", label: "Tank & Water" },
  { id: "cframe", label: "Moving-X Wire C-Frame" },
  { id: "utable", label: "Dual-Supported Y 3-Sided U-Table + Clamps" },
  { id: "encl", label: "Enclosures: Logic and Power boxes + lids (hide to see electronics)" },
  { id: "elec", label: "Electronics: boards, parts, DROK PSU, Uno + shield, 12 V supply, resistor, pump" },
  { id: "cables", label: "Wiring (color coded)" },
  { id: "labels", label: "Labels" },
  { id: "work", label: "Workpiece (170.6 x 107.5 x 20 plate blank)" },
];
''' + src[i1:]
    i0 = src.index("const PRESETS = ["); i1 = src.index("type M4")
    src = src[:i0] + '''const ELV = { encl: false, elec: true, cables: true, labels: true };
const PRESETS = [
  { label: "Isometric", yaw: -0.8, pitch: 0.5, ortho: false, dist: 1250, tgt: [105, 215, 80], vis: { encl: true } },
  { label: "Side Y-Z", yaw: 0, pitch: 0, ortho: true, dist: 1250, tgt: [105, 215, 80] },
  { label: "Top X-Y", yaw: -Math.PI / 2, pitch: Math.PI / 2 - 0.0005, ortho: true, dist: 1250, tgt: [105, 215, 80] },
  { label: "Front X-Z", yaw: -Math.PI / 2, pitch: 0, ortho: true, dist: 1250, tgt: [105, 215, 80] },
  { label: "Electronics view (enclosures hidden)", yaw: 1.95, pitch: 0.4, ortho: false, dist: 760, tgt: [150, 380, 120], vis: ELV },
  { label: "Logic board close-up", yaw: Math.PI / 2, pitch: 0, ortho: true, dist: 330, tgt: [105, 380, 140], vis: ELV },
  { label: "Power board close-up", yaw: Math.PI / 2, pitch: 0, ortho: true, dist: 330, tgt: [205, 380, 140], vis: ELV },
];

''' + src[i1:]
    src = rep(src, "{ frame: true, tank: true, cframe: true, utable: true, elec: true, work: true }", "{ frame: true, supply: true, tank: true, cframe: true, utable: true, encl: true, elec: true, cables: true, labels: true, work: true }")
    src = rep(src, "cam: { yaw: -0.8, pitch: 0.5, dist: 1100, tgt: [130, 215, 70], ortho: false }", "cam: { yaw: -0.8, pitch: 0.5, dist: 1250, tgt: [105, 215, 80], ortho: false }")
    # cables: group + strands
    src = rep(src, "const ns = c.off > 0 ? 2 : 1;", "const ns = c.off > 0 ? c.cols.length : 1;")
    src = rep(src, 'g: "elec", mv: "", col: parseCol(c.cols[s])', 'g: "cables", mv: "", col: parseCol(c.cols[s])')
    src = rep(src, "function strandPts(rs: number[][], off: number, pitch: number, k: number): number[][] {", "function strandPts(rs: number[][], off: number, pitch: number, k: number, nst: number): number[][] {")
    src = rep(src, "+ k * Math.PI;", "+ (k * 2 * Math.PI) / nst;")
    src = rep(src, "strandPts(cache[c.n], c.off, c.pitch, d.strand)", "strandPts(cache[c.n], c.off, c.pitch, d.strand, c.cols.length)")
    # dynamic supply wire span
    src = rep(src, "    // water volume", '''    const spanD: any = { name: "wire_span", g: "supply", mv: "", col: parseCol(META.span.c), alpha: 1.0, pb: gl.createBuffer(), nb: gl.createBuffer(), n: 0 };
    draws.push(spanD);
    // water volume''')
    src = rep(src, "S.cabKey = ckey; const cache: any = {};", '''S.cabKey = ckey; const cache: any = {};
        { const sa = META.span.a; const sb = [S.cx + META.span.dx, sa[1], sa[2]]; const stb = tube([sa, sb], META.span.r, 6);
          gl.bindBuffer(gl.ARRAY_BUFFER, spanD.pb); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(stb.p), gl.DYNAMIC_DRAW);
          gl.bindBuffer(gl.ARRAY_BUFFER, spanD.nb); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(stb.n), gl.DYNAMIC_DRAW);
          spanD.n = stb.p.length / 3; }''')
    # label overlay
    src = rep(src, "  const cvRef = useRef<HTMLCanvasElement | null>(null);", "  const cvRef = useRef<HTMLCanvasElement | null>(null);\n  const lbRef = useRef<HTMLCanvasElement | null>(null);")
    src = rep(src, "      pass(false); pass(true); gl.depthMask(true);", '''      pass(false); pass(true); gl.depthMask(true);
      const lc = lbRef.current;
      if (lc) {
        const cw = cv.width; const ch = cv.height;
        if (lc.width !== cw || lc.height !== ch) { lc.width = cw; lc.height = ch; }
        const g2: any = lc.getContext("2d");
        if (g2) {
          g2.clearRect(0, 0, cw, ch);
          if (S.vis.labels) {
            const fs = Math.max(11, Math.round(ch / 50)); g2.font = fs + "px sans-serif"; g2.textBaseline = "middle"; g2.lineWidth = 1;
            const placed: number[][] = [];
            for (const L of META.labels) {
              if (!S.vis[L[4]]) continue;
              if (L[5] && S.vis[L[5]]) continue;
              const lx = L[1]; const ly = L[2]; const lz = L[3];
              const qx = vp[0] * lx + vp[4] * ly + vp[8] * lz + vp[12]; const qy = vp[1] * lx + vp[5] * ly + vp[9] * lz + vp[13]; const qw = vp[3] * lx + vp[7] * ly + vp[11] * lz + vp[15];
              if (qw <= 0) continue;
              const px = (qx / qw * 0.5 + 0.5) * cw; const py = (1 - (qy / qw * 0.5 + 0.5)) * ch;
              if (px < 0 || px > cw || py < 0 || py > ch) continue;
              const tw = g2.measureText(L[0]).width + 10; const th = fs + 6;
              const cands = [[12, -20], [12, 20], [-tw - 12, -20], [-tw - 12, 20], [12, -44], [12, 44], [-tw - 12, -44], [-tw - 12, 44], [12, -68], [12, 68], [-tw - 12, -68], [-tw - 12, 68], [12, -92], [-tw - 12, 92]];
              let best = cands[0];
              for (const cd of cands) {
                const rx = px + cd[0]; const ry = py + cd[1] - th / 2; let ok = rx > 0 && rx + tw < cw && ry > 0 && ry + th < ch;
                for (const q of placed) { if (rx < q[0] + q[2] + 3 && rx + tw + 3 > q[0] && ry < q[1] + q[3] + 2 && ry + th + 2 > q[1]) { ok = false; break; } }
                if (ok) { best = cd; break; }
              }
              const rx = px + best[0]; const ry = py + best[1] - th / 2;
              placed.push([rx, ry, tw, th]);
              g2.strokeStyle = L[6]; g2.beginPath(); g2.moveTo(px, py); g2.lineTo(best[0] > 0 ? rx : rx + tw, py + best[1]); g2.stroke();
              g2.fillStyle = L[6]; g2.beginPath(); g2.arc(px, py, 3, 0, Math.PI * 2); g2.fill();
              g2.fillStyle = "rgba(14,16,20,0.80)"; g2.fillRect(rx, ry, tw, th);
              g2.fillStyle = L[6]; g2.fillText(L[0], rx + 5, ry + th / 2 + 1);
            }
          }
        }
      }''')
    old = '<canvas ref={cvRef} style={{ width: "100%", height: 560, display: "block", touchAction: "none", borderRadius: 12, border: "1px solid " + theme.border.default, background: theme.bg.subtle }} />'
    src = rep(src, old, '<div style={{ position: "relative" }}>' + old + '<canvas ref={lbRef} style={{ position: "absolute", left: 0, top: 0, width: "100%", height: 560, pointerEvents: "none", borderRadius: 12 }} /></div>')
    src = rep(src, "<Text>Drag to orbit, right drag or two fingers to pan, wheel or pinch to zoom.</Text>", "<Text>Drag to orbit, right drag or two fingers to pan, wheel or pinch to zoom. The three electronics buttons hide the enclosure shells and turn the labels on. Use the Enclosures toggle under Layers to put the boxes back.</Text>")
    # presets with tgt + vis
    src = rep(src, "c.tgt = [165, 150, 95]; st.current.dirty = true; };", '''c.tgt = p.tgt ? [p.tgt[0], p.tgt[1], p.tgt[2]] : [165, 150, 95];
    if (p.vis) { const n: { [k: string]: boolean } = {}; for (const k of Object.keys(vis)) n[k] = vis[k]; for (const k of Object.keys(p.vis)) n[k] = p.vis[k]; setVis(n); }
    st.current.dirty = true; };''')
    src = rep(src, 'title="Rev 3 Wire EDM: interactive 3D assembly"', 'title="Rev 3.2 Wire EDM: interactive 3D assembly"')
    # readout cells
    a = src.index('<div style={cell}><div style={lab}>DROK 0-60 V 8 A bench PSU</div>')
    b = src.index("</div>\n      </Section>\n<Section heading=\"Viewer\">")
    cells = '''<div style={cell}><div style={lab}>Rear columns (2020, cut from one spare bar)</div><div style={val}>2 x 108 mm, 216 mm used</div><div style={lab}>84 mm offcut, 2 full 300 mm spares left; T-plate at the top and bottom of each column, printed gusset on the back that doubles as the enclosure mount</div></div>
          <div style={cell}><div style={lab}>Wire supply (stationary)</div><div style={val}>spool on the rear shelf, X 289 Y 428 Z 198</div><div style={lab}>three pulleys (F1 fixed, F2 and F3 on the C-frame), wire enters the guide at 0.000 deg plumb; fleet angle 0.000 deg at every carriage pulley, 8.1 deg worst case at the spool exit</div></div>
          <div style={cell}><div style={lab}>DROK 0-60 V 8 A bench PSU</div><div style={val}>X 52 to 267, Y 352 to 467, Z -5 to 45</div><div style={lab}>on the bench behind the rear frame, under the two boxes; posts face +Y</div></div>
          <div style={cell}><div style={lab}>Uno + CNC Shield V3 (tray r3_15)</div><div style={val}>X -45 to 41, Y 357 to 427</div><div style={lab}>12 V from the distribution block lands on the blue 12-36 V terminal</div></div>
          <div style={cell}><div style={lab}>Motors (as owned)</div><div style={val}>Y: NEMA17 48 mm | X: NEMA17 34 mm</div><div style={lab}>Y motor at the front (Y -60), X motor at the left (X -46), 4-core cables from the shield headers</div></div>
          <div style={cell}><div style={lab}>Wiring audit</div><div style={val}>0.000 mm3 cable overlaps</div><div style={lab}>nominal, 4 extremes and the 101-pose grid, including the slot exits of both boxes</div></div>
        '''
    src = src[:a] + cells + src[b:]
    # replace the old wiring section
    a = src.index('<Section heading="Benchtop electronics and wiring'); b = src.index('<Section heading="Uno + CNC shield: what to do">')
    sec = '''<Section heading="Electronics detail (hide the Enclosures layer to see it)">
        <Text>Use the Electronics view button, or switch off the Enclosures layer. Everything inside the Logic box (p13 base, p14 lid) and the Power box (p11 base, p12 lid) is modelled with the boards on 8 mm printed stand-offs and the wires leaving through the 48 degree comb slots.</Text>
        <div style={{ display: "grid", gap: 6 }}>
          <div style={lab}><b>Logic board 5 x 7 cm</b> (left box): Raspberry Pi Pico on header sockets with the USB end facing the box USB window, TC4420EPA gate driver in a DIP-8 socket, sense divider (two resistors) beside it, terminals for 12 V in, gate + GND out and the sense leads.</div>
          <div style={lab}><b>Power board 5 x 7 cm</b> (right box): two 4.7 uF film capacitors (the cap bank), SR5200 Schottky diode, IRFP250N MOSFET with a finned heatsink, terminals for DROK in, gate in, resistor and spark out.</div>
          <div style={lab}><b>50 W 10 ohm resistor</b>: outside the box, on four 8 mm stand-offs off the right gusset, in free air so it can shed heat.</div>
        </div>
        <Text>Wire colors (all routed on the fixed structure, only the worm motor lead and the two spark leads flex):</Text>
        <div style={{ display: "grid", gap: 6 }}>
          <div style={lab}><b style={{ color: "#e03131" }}>Red + black twisted pair</b>: DROK 0-60 V + and - posts to the Power board PSU terminal, then on to the 10 ohm resistor, cap bank and IRFP250N source/GND.</div>
          <div style={lab}><b style={{ color: "#f06595" }}>Pink pair</b>: Power board to the 50 W 10 ohm resistor leads.</div>
          <div style={lab}><b style={{ color: "#fcc419" }}>Yellow + white twisted pair</b>: Logic board TC4420 gate + GND to the Power board IRFP250N gate + source/GND.</div>
          <div style={lab}><b style={{ color: "#15aabf" }}>Cyan pair</b>: sense leads from the spark output tap on the Power board to the Logic board divider and Pico ADC.</div>
          <div style={lab}><b style={{ color: "#e03131" }}>Red + black twisted</b> spark pair from the Power board output: red (+) to the workpiece clamp, black (-) to the upper brass wire guide (slack bows follow the Y table and the X C-frame).</div>
          <div style={lab}><b style={{ color: "#ff922b" }}>Orange + black</b>: 12 V 2 A supply to the distribution block, then to the CNC Shield V3 blue terminal, the Logic board (TC4420 supply), the worm gear motor (slack bow rides the C-frame) and the 12 V pump.</div>
          <div style={lab}><b style={{ color: "#40c057" }}>Green 4-core</b>: X stepper (shorter NEMA17). <b style={{ color: "#4dabf7" }}>Blue 4-core</b>: Y stepper (taller NEMA17). Both from the shield driver headers.</div>
        </div>
        <Text>Move the sliders to see the slack bows change shape. Cable length stays constant, and nothing goes taut or touches a part anywhere in the audited travel.</Text>
      </Section>
      '''
    src = src[:a] + sec + src[b:]
    src = rep(src, "Power the shield from its own 12 to 24 V DC supply on the green terminal.", "Power the shield from the 12 V 2 A supply on the blue 12-36 V terminal.")
    return src
