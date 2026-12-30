
import json,re
BT=chr(96)
S={d['file']:d for d in json.load(open('wirefeed_summary.json'))}
A=json.load(open('audit_wirefeed.json'))
md=open('MANIFEST.md').read()
def row(num,f,note):
    d=S[f]; e=d['extents']
    return "| %s | %s%s%s | %d | %.1f × %.1f × %.1f | %.2f | %.1f | PASS (wt, wc, 1 body, 0 ovh) | %s |"%(num,BT,f,BT,d['qty'],e[0],e[1],e[2],d['vol_cm3'],d['est_abs_g'],note)
F={'07':'07_x_workpiece_dipper_arm_x1.stl','07b':'07b_dipper_stem_plate_x1.stl','07c':'07c_blank_clamp_frame_x1.stl','08':'08_upper_mk8_nozzle_holder_x1.stl','08b':'08b_upper_supply_spool_holder_x1.stl','09':'09_lower_j_arm_ceramic_guide_x1.stl','09b':'09b_rear_abs_return_pulley_x1.stl','09d':'09d_front_bearing_retainer_flange_x2.stl'}
N={'07':'REDESIGNED (3 parts 07/07b/07c): carriage bracket with Tr8x2 nut flange (same 4x M3 on carX) plus an L link to the -X side; M3 screws drop into 07b. Prints flat on Z=161',
'07b':'NEW: stem plate hangs on the -X side of the blank (X -76..-64 from carX), 45 deg gusset, so the whole Y window belongs to the blank. Prints on its X face',
'07c':'NEW: blank clamp frame, 85 x 85 pocket, 2.0 mm rails, 4 corner pads (blank bottom Z 37.5), 2 M3 edge-clamp screws (no holes in blank). Frame bottom Z 32.5. Prints flat',
'08':'REDESIGNED for wire at Y=149.35: stem BEHIND the wire (Y 159.35..169.35), boss reaches forward, guide MK8 raised to tip Z 195; M6 stack + ring terminal metal to metal',
'08b':'REDESIGNED: spool yoke now in FRONT of the wire (spool centre Y 131.35) so the supply wire still drops plumb; M8x65 axle, felt + adjuster nut drag',
'09':'REDESIGNED: 90-degree under-pass J-arm, bearing at Y 160.35, 82 mm bottom leg with low web (X +-10, Z 1.5..4.0), hooks over rear rim, 0 tank holes',
'09b':'Unchanged: 22 OD x 7 grooved ABS pulley, 608-ZZ drop-in (print qty 2 incl. spare)',
'09d':'Unchanged: D26 x 1.8 flange keeps wire on the front 608-2RS (print 2)'}
out=[]
for L in md.split('\n'):
    m=re.match(r"\| (07|08|08b|09|09b|09d) \|",L)
    if m:
        k=m.group(1)
        if k=='07':
            out.append(row('07',F['07'],N['07'])); out.append(row('07b',F['07b'],N['07b'])); out.append(row('07c',F['07c'],N['07c']))
        else: out.append(row(k,F[k],N[k]))
        continue
    out.append(L)
md='\n'.join(out)
md=md.replace('## Rev 2 STL Parts List (16 Files incl. wire-feed update, All Verified PASS)','## Rev 2 STL Parts List (18 Files incl. centred-wire update, All Verified PASS)')
i=md.index('## Wire-Feed Assembly Update'); j=md.index('## Preview Renders')
pz=A['poses']
def pose(k): return pz[k]
add="""## Wire-Feed Assembly Update B (2026-12-22, CENTRED WIRE, supersedes Update A and the Y=195 numbers)
Y=195 versions are kept in BT_prev_y195BT; the 180-deg wrap versions in BT_prev_180wrapBT. Scripts: BTbuild_wirefeed.pyBT, BTscene_wirefeed.pyBT, BTaudit_wirefeed.pyBT (results BTaudit_wirefeed.jsonBT), BTrender_wirefeed.pyBT. Print estimates and queue: the print coordinator.
- **Wire position:** exact Y midpoint between the print coordinator's front rim lip (Y=57.5, read from the rim STL section) and the vertical spent wire (Y=241.2): **Y_wire = 149.35** (acrylic inner faces are 54.4 front / 249.6 rear at the floor). Clear in FRONT of the wire = **91.85 mm**, BEHIND the wire = **91.85 mm** (was 46.2 behind and about 141 in front).
- **Plumb:** 0.0000 mm lateral offset over 190.4 mm = **0.000 deg** (guide MK8, power MK8, wire, front 608-2RS tangent, all X=165.0, Y=149.35).
- **Overlaps:** **0.000 mm³** between all solids at nominal c=(165, 86.35), at both Y limits (c_y 44.35 and 128.35), both X limits (c_x 123 and 207) and at the mechanical Y extremes c_y=40 and 130, with an 80 x 80 x 50 and an 84 x 84 x 50 blank. The only intersection is the intended wire kerf through the blank. At c_y=130 the wire reaches the front rail of 07c (that is why the cut window ends at 128.35).
- **Collision-free carriage window (1 mm / 2 mm sweeps, solids only):** c_y 40..130 (full 90 mm), c_x 122..212 (stem plate vs the print coordinator's rim lip below, 08 holder above). Cutting window with the wire inside the pocket: **c_y 44.35..128.35 (84 mm) and c_x 123..207 (84 mm)**. Set X soft limits to about 122..212 so the stem plate never reaches the rim lip.
- **Usable workpiece envelope:** pocket **85 (X) x 85 (Y) x 52.5 (Z)** mm: blank up to 84 x 84, Z from 37.5 (pad tops) to 90 (waterline; nozzle tip is at 95.0). A full 80 x 80 x 50 blank is the audited case. Round contours up to about 82 to 84 mm diameter (corner pads stay 8 mm outside an 84 mm circle).
- **Z:** return wire Z=6.5; J-arm top Z=27.5; 09d flange tops Z=30.5; carrier frame bottom Z=32.5 (2.0 clear); blank bottom Z=37.5 (31.0 above the return wire). The flange tops, not the return wire, limit how low the shelf can go.
- **Edge clamping:** 2 M3 screws through 07c ears push the blank to the -X fence, 4 corner pads support it, nothing is drilled in the blank. 07c rails and pads are in the wire plane only outside the pocket edge.
- **Min gaps (mm, over all audited poses):** 07c to 09d flanges 2.0; stem plate to rim lip 2.7; 07c to 09 stem ribs 3.15; 07c to front bearing 4.0; stem plate to acrylic 4.48; 07c to return wire 5.19; 07c to 09b 5.22; 07 to 08 6.0; blank to power nozzle 7.5; blank to 08 8.4; blank edge to return wire 9.69 (9.85 at c_y max edge); blank front edge to lip 9.85 at c_y min.
- **Print notes:** 07 prints flat on Z, 07b on its X face, 07c flat; 09b qty 2, 09d qty 2; 10 stays ON HOLD (worm motor not arrived). 06 right-side 608-ZZ roller leg is unchanged. Spool dims (48 flange x 32 wide, bore 10) are assumed and the MK8 thread length (6.0) must be measured. the print coordinator handles print time and queue estimates.
- **Side profile drawing:** BTwire_feed_side_profile.pngBT (main Y-Z view, plan view, zoom C pocket, zoom D under-pass).
""".replace('BT',BT)
md=md[:i]+add+'\n'+md[j:]
open('MANIFEST.md','w').write(md)
print(md.count('Update B'))
