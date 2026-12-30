# Rev 3.1 additions applied on top of the Rev 3 page source produced by build_page.py
def apply(src):
    def rep(s_, a, b, count=1):
        assert s_.count(a) == count, (a[:70], s_.count(a))
        return s_.replace(a, b)
    helpers = open("project files").read()
    src = rep(src, "const VS = [", helpers + "const VS = [")
    old = 'for (const w of META.wires) { const tb = tube(w.pts, 0.7, 6); mk("wire", "wire", "", parseCol(w.c), 1.0, tb.p, tb.n); }'
    new = old + """
    const cabDraws: any[] = [];
    for (const c of META.cables) {
      const ns = c.off > 0 ? 2 : 1;
      for (let s = 0; s < ns; s++) {
        const d: any = { name: "cable_" + c.n, g: "elec", mv: "", col: parseCol(c.cols[s]), alpha: 1.0, pb: gl.createBuffer(), nb: gl.createBuffer(), n: 0, cab: c, strand: s };
        draws.push(d); cabDraws.push(d);
      }
    }"""
    src = rep(src, old, new)
    old = "      const pass = (transparent: boolean) => {"
    new = """      const ckey = S.cx.toFixed(3) + "|" + S.cy.toFixed(3);
      if (S.cabKey !== ckey) {
        S.cabKey = ckey; const cache: any = {};
        for (const d of cabDraws) {
          const c = d.cab; if (!cache[c.n]) cache[c.n] = resamplePts(cablePts(c, S.cx, S.cy), 2.0);
          const sp = strandPts(cache[c.n], c.off, c.pitch, d.strand); const tb = tube(sp, c.r, 6);
          gl.bindBuffer(gl.ARRAY_BUFFER, d.pb); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(tb.p), gl.DYNAMIC_DRAW);
          gl.bindBuffer(gl.ARRAY_BUFFER, d.nb); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(tb.n), gl.DYNAMIC_DRAW);
          d.n = tb.p.length / 3;
        }
      }
""" + old
    src = rep(src, old, new)
    src = rep(src, '{ id: "elec", label: "Electronics Boxes" }', '{ id: "elec", label: "Electronics and Wiring (PSU, Uno + shield, boxes, cables)" }')
    src = src.replace("dist: 900", "dist: 1100").replace("tgt: [150, 200, 95]", "tgt: [130, 215, 70]").replace("c.tgt = [150, 200, 95]", "c.tgt = [130, 215, 70]")
    a = "from the left riser</div></div>"
    cells = a + """
          <div style={cell}><div style={lab}>DROK 0-60 V 8 A bench PSU</div><div style={val}>X 52 to 267, Y 352 to 467, Z -5 to 45</div><div style={lab}>215 x 115 x 50 on the bench behind the rear frame, under the two boxes; front panel and posts face +Y, 110/220 V switch on the left side</div></div>
          <div style={cell}><div style={lab}>Uno + CNC Shield V3 + 2 A4988 (tray r3_15)</div><div style={val}>X -45 to 41, Y 357 to 427, Z -5 to 33</div><div style={lab}>on the bench behind the X motor, USB and 12-36 V terminal face left; 86 x 70 mm tray</div></div>
          <div style={cell}><div style={lab}>Motors (as owned)</div><div style={val}>Y: NEMA17 48 mm body | X: NEMA17 34 mm body</div><div style={lab}>Y motor now reaches Y -60 at the front, X motor reaches X -46 on the left</div></div>
          <div style={cell}><div style={lab}>Spark leads from the Power Board</div><div style={val}>red (+) 40 cm | black (-) 41 cm</div><div style={lab}>8 cm twisted trunk, then slack bows: red follows the table in Y, black follows the C-frame in X</div></div>"""
    src = rep(src, a, cells)
    a = '<Section heading="Why Y is 107.5 mm and X is 149 mm">'
    sec = """<Section heading="Benchtop electronics and wiring (toggle with the Electronics and Wiring layer)">
        <Text>Everything electrical sits on the bench or on the fixed rear structure, nothing rides on a moving part. The DROK supply rests on its feet behind the rear 2020 bar, under the Logic and Power boxes. The Uno stack sits on the printed r3_15 tray to its left, behind the X motor.</Text>
        <div style={{ display: "grid", gap: 6 }}>
          <div style={lab}><b style={{ color: "#fcc419" }}>Yellow + white</b> twisted pair: Gate + GND, Logic Board to Power Board, 12 cm, dropped in a U between the two boxes.</div>
          <div style={lab}><b style={{ color: "#e03131" }}>Red</b> and <b>black</b> 16 AWG: DROK + and - posts to the Power Board, 18 cm each, up and over the top of the supply.</div>
          <div style={lab}><b style={{ color: "#e03131" }}>Red</b> + <b>black</b> 18 AWG twisted trunk, 8 cm, from the Power Board to a split point at X 276 (right of the right post, under the beam).</div>
          <div style={lab}><b style={{ color: "#e03131" }}>Red (+)</b> to the right clamp screw on the work table, 32 cm bow that rides the 107.5 mm Y travel. Total 40 cm.</div>
          <div style={lab}><b>Black (-)</b> to the upper MK8 nozzle lead, 26 cm bow that rides the 149 mm X travel plus 7 cm up the nozzle riser. Total 41 cm.</div>
        </div>
        <Text>Move the sliders to see the bows change shape. Cable length stays constant, and the slack never goes taut or touches a part anywhere in the audited travel.</Text>
      </Section>
      <Section heading="Uno + CNC shield: what to do">
        <Text>1. Flash GRBL 1.1 to the Uno first, with nothing on the shield (Arduino IDE, add the grbl folder as a library, open File, Examples, grbl, grblUpload, upload).</Text>
        <Text>2. Put pin headers on both A4988 modules (they usually ship loose; I can walk you through it, or buy pre-soldered). On the shield, fit all three jumpers under each driver for 1/16 microstepping.</Text>
        <Text>3. Set each driver current before the motors are connected: Vref = 0.8 x motor amps for 0.1 ohm clone boards (0.54 x amps for 0.068 ohm Pololu boards). Measure on the pot with a meter, then turn the pot slowly.</Text>
        <Text>4. Power the shield from its own 12 to 24 V DC supply on the green terminal. Never from the DROK, A4988 drivers die above 35 V. Plug drivers in only with power off, pot end matching the silkscreen.</Text>
        <Text>5. Find each motor's two coil pairs by continuity with a meter, one pair to 1A/1B and the other to 2A/2B. If an axis runs backwards, flip it in GRBL with $3 instead of rewiring.</Text>
        <Text>6. Plug in USB, open a GRBL sender such as Universal Gcode Sender, and set steps per mm in $100 (X) and $101 (Y): 200 x 16 / screw lead in mm. For a 2 mm lead Tr8x2 that is 1600, for an 8 mm lead it is 400, so check the listing.</Text>
      </Section>
      """ + a
    src = rep(src, a, sec)
    return src
