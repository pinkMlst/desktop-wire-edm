import json
src = open("project files").read()
sc = json.load(open("project files"))
cuts = json.load(open("project files"))
lines = src.split("\n")
assert lines[2].startswith("const META") and lines[3].startswith("const V64") and lines[4].startswith("const I64")
sc["meta"].setdefault("wires", [])
lines[2] = "const META: any = " + json.dumps(sc["meta"], separators=(",", ":")) + ";"
lines[3] = 'const V64 = "' + sc["v"] + '";'
lines[4] = 'const I64 = "' + sc["i"] + '";'
src = "\n".join(lines)
def rep(a, b, n=1):
    global src
    assert src.count(a) == n, (src.count(a), a[:70])
    src = src.replace(a, b)
rep('Rev 3.2 Wire EDM: interactive 3D assembly', 'Rev 3.3 Wire EDM: interactive 3D assembly')
rep('label: "Frame (2020 bars and columns, plates, gussets, risers)"', 'label: "Frame (2020 bars and columns, front and rear T-plates, risers)"')
rep('label: "Stationary wire supply (spool, shelf, F1 pulley, supply wire)"', 'label: "Stationary wire supply (centre spool and riser, fairlead bridge, F0 and F1 pulleys, supply wire)"')
rep('label: "Enclosures: Logic and Power boxes + lids (hide to see electronics)"', 'label: "Enclosures: Logic, Power and Uno boxes + lids (hide to see electronics)"')
rep('12 V supply, resistor, pump"', '12 V supply, 2 Wago nuts, slanted resistor, pump"')
rep('T-plate at the top and bottom of each column, printed gusset on the back that doubles as the enclosure mount', '60 x 60 x 5 T-plate front and rear at the top and bottom of each column (8 in total, 6 already printed, 2 more to print); the boxes bolt to the column rear faces with M3 ears, no gusset slabs')
rep('<div style={val}>spool on the rear shelf, X 289 Y 428 Z 198</div><div style={lab}>three pulleys (F1 fixed, F2 and F3 on the C-frame), wire enters the guide at 0.000 deg plumb; fleet angle 0.000 deg at every carriage pulley, 8.1 deg worst case at the spool exit</div>', '<div style={val}>centre spool above the lane between the boxes, X 154.8 Y 379 Z 199</div><div style={lab}>riser clamped to the rear of the beam, wire runs +X to fairlead F0, back along -Y to F1, then F2 and F3 on the C-frame; enters the guide at 0.000 deg plumb; spool exit fleet angle 7.1 deg worst case (129 mm to F0)</div>')
rep('Uno + CNC Shield V3 (tray r3_15)</div><div style={val}>X -45 to 41, Y 357 to 427</div><div style={lab}>12 V from the distribution block lands on the blue 12-36 V terminal</div></div>', 'Uno + CNC Shield V3 enclosure (r3_15a base, r3_15b vented lid)</div><div style={val}>X -57 to 47, Y 351 to 433</div><div style={lab}>USB-B window, open U-slots with lid teeth for the X and Y stepper cables and the 12 V pair, vents over both A4988 heatsinks</div></div>\n          <div style={cell}><div style={lab}>12 V distribution</div><div style={val}>2 x Wago 221-415 5-port lever nuts</div><div style={lab}>30 x 18 x 8.5 mm each, translucent with orange levers; +12 V nut low, GND nut stacked above it, ports face -Y at X -97 to -73 (pump, worm, Logic, Shield, supply)</div></div>\n          <div style={cell}><div style={lab}>50 W 10 ohm resistor (RX24, gold)</div><div style={val}>flat on the rear bar, slanted 28.3 deg</div><div style={lab}>both ears on the T-slot centreline, 2 M3 screws and T-nuts; lugs at X 131 / Y 346 (rear) and X 189 / Y 314 (front)</div></div>')
rep('Everything inside the Logic box (p13 base, p14 lid) and the Power box (p11 base, p12 lid) is modelled with the boards on 8 mm printed stand-offs and the wires leaving through the 48 degree comb slots.', 'Everything inside the Logic box (r3_13 base, r3_14 lid) and the Power box (r3_11 base, r3_12 lid) is modelled with the boards on 10.6 mm printed stand-offs. Wires pass through open-topped U-slots in the walls; the lids carry matching clamping teeth, so tightening the lid grips every cable (strain relief).')
rep('terminals for DROK in, gate in, resistor and spark out.', 'terminals for the resistor lug + DROK - pair, sense out, gate in and spark out. The board is turned 180 deg so every pad faces the Logic box: gate and sense cross the lane in aligned slots, the PSU pair enters from below and the spark pair leaves through the bottom wall.')
rep('<b>50 W 10 ohm resistor</b>: outside the box, on four 8 mm stand-offs off the right gusset, in free air so it can shed heat.', '<b>50 W 10 ohm resistor</b>: outside the box, flat on the 2020 rear bar (the bar is its heatsink), slanted 28.3 deg so both ears land on the T-slot centreline. In series with DROK +.')
rep('<b style={{ color: "#e03131" }}>Red + black twisted pair</b>: DROK 0-60 V + and - posts to the Power board PSU terminal, then on to the 10 ohm resistor, cap bank and IRFP250N source/GND.', '<b style={{ color: "#e03131" }}>Red single wire</b>: DROK + post, over the DROK, to the front resistor lug (the resistor sits inline in the + rail).')
rep('<b style={{ color: "#f06595" }}>Pink pair</b>: Power board to the 50 W 10 ohm resistor leads.', '<b style={{ color: "#f06595" }}>Pink + black twisted pair</b>: Power board HV-in / GND pad down through the bottom slot to a split point over the DROK; pink goes to the rear resistor lug, black goes to the DROK - post.')
rep('<b style={{ color: "#ff922b" }}>Orange + black</b>: 12 V 2 A supply to the distribution block, then to the CNC Shield V3 blue terminal, the Logic board (TC4420 supply), the worm gear motor (slack bow rides the C-frame) and the 12 V pump.', '<b style={{ color: "#ff922b" }}>Orange + black</b>: 12 V 2 A supply into the two Wago nuts (orange to the +12 V nut, black to the GND nut, each pair splits vertically at the ports), then out to the CNC Shield V3 blue terminal, the Logic board (TC4420 supply), the worm gear motor (slack bow rides the C-frame) and the 12 V pump.')
rep('(slack bows follow the Y table and the X C-frame).</div>', '(slack bows follow the Y table and the X C-frame). It leaves the Power box through the bottom wall and runs under the box to the right side.</div>')
rows = "".join('<div style={lab}>%s</div><div style={val}>%d mm</div><div style={val}>%.2f in</div>' % (c["name"].replace(" -> ", " to "), c["mm"], c["inch"]) for c in cuts)
sec = '''<Section heading="Wire cut lengths (Rev 3.3)">
        <Text>Each length is the conductor run from terminal to terminal along the audited route, including the twist take-up and the short pad stubs, at the worst case of the 101-pose travel for the two flexing spark leads. Add about 6 mm per end for stripping and the ring lug barrel. The Wago ends already include the 11 mm strip that sits inside the lever nut.</Text>
        <div style={{ display: "grid", gridTemplateColumns: "minmax(0, 3fr) 90px 90px", gap: 6, alignItems: "center" }}>''' + rows + '''</div>
      </Section>
      <Section heading="What changed in Rev 3.3">
        <div style={{ display: "grid", gap: 6 }}>
          <div style={lab}>Rear gusset slabs removed. Compact 5 mm rear T-plates now mirror the front ones, and the Logic and Power boxes bolt to the column rear faces through M3 ears and 10 mm spacers.</div>
          <div style={lab}>Spool moved to a centre mount on a slim riser behind the beam, above the lane between the boxes. The old right-rear shelf is gone; the fairlead bridge now only carries F0 and F1.</div>
          <div style={lab}>Strain relief: open-topped U-slots in the box walls, clamped by teeth on the lids. Gate, GND and sense pass straight across the lane in aligned slots.</div>
          <div style={lab}>Uno + CNC Shield V3 now lives in a vented enclosure (r3_15a base, r3_15b lid) with USB-B window and U-slots, and it is part of the Enclosures toggle.</div>
        </div>
      </Section>
      <Section heading="Uno + CNC shield: what to do">'''
rep('<Section heading="Uno + CNC shield: what to do">', sec)
open("project files", "w").write(src)
print(len(src))
