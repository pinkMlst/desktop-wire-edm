
import json,re
BT=chr(96)
S={d['file']:d for d in json.load(open('wirefeed_summary.json'))}
for f,d in S.items(): print(f,d['extents'],d['vol_cm3'],d['est_abs_g'],d['qty'],d['ok'])
md=open('MANIFEST.md').read()
def row(num,f,d,note):
    e=d['extents']
    return "| %s | %s%s%s | %d | %.1f × %.1f × %.1f | %.2f | %.1f | PASS (wt, wc, 1 body, 0 ovh) | %s |"%(num,BT,f,BT,d['qty'],e[0],e[1],e[2],d['vol_cm3'],d['est_abs_g'],note)
n8='08_upper_mk8_nozzle_holder_x1.stl'; n8b='08b_upper_supply_spool_holder_x1.stl'; n9='09_lower_j_arm_ceramic_guide_x1.stl'; n9b='09b_rear_abs_return_pulley_x1.stl'; n9d='09d_front_bearing_retainer_flange_x2.stl'
notes={
n8:'REDESIGNED: plumb MK8 power nozzle + upper guide MK8; M6 threads clear above ABS so the 18 AWG ring terminal is clamped metal to metal between M6 washer and thin M6 nut',
n8b:'NEW: yoke under upper arm (2x M3 T-nut), M8x65 axle, felt + adjuster nut friction drag; supply wire drops plumb into guide nozzle',
n9:'REDESIGNED: 90-degree under-pass J-arm, hooks over rear rim (0 tank holes), single-lug D8.2 M8 clevis for the 608-2RS, fairlead slot, printed on its flat face',
n9b:'NEW: 22 OD x 7 grooved ABS pulley, 608-ZZ drop-in, turns the return wire up the rear wall (print qty 2 incl. spare)',
n9d:'NEW: D26 x 1.8 flange, keeps wire on front 608-2RS (print 2)'}
out=[]
for L in md.split('\n'):
    if L.startswith('| 08 |'):
        out.append(row('08',n8,S[n8],notes[n8])); out.append(row('08b',n8b,S[n8b],notes[n8b])); continue
    if L.startswith('| 09 |'):
        out.append(row('09',n9,S[n9],notes[n9])); out.append(row('09b',n9b,S[n9b],notes[n9b])); out.append(row('09d',n9d,S[n9d],notes[n9d])); continue
    if L.startswith('| 10 |'):
        L=L.replace('Compatible worm motor mount on -X face of wire column (hold until motor arrives)','ON HOLD until the worm motor arrives. STL unchanged; mounted mirrored so it extends forward (origin X=155, Y=296.5, Z=205) on the rear column')
    out.append(L)
md='\n'.join(out)
md=md.replace('## Rev 2 STL Parts List (12 Files, All Verified PASS)','## Rev 2 STL Parts List (16 Files incl. wire-feed update, All Verified PASS)')
add="""
## Wire-Feed Assembly Update (2026-12-22, 90-degree under-pass, replaces the 180-degree wrap)
Previous 08/09 STLs and the old audit are kept in BT_prev_180wrapBT. Scripts: BTbuild_wirefeed.pyBT, BTscene_wirefeed.pyBT, BTaudit_wirefeed.pyBT (results in BTaudit_wirefeed.jsonBT), BTrender_wirefeed.pyBT.
- **Overlaps:** 0.000 mm³ between all solids at the nominal pose. The only intersection is the intended wire kerf through the blank (wire_cut vs blank, 1.536 mm³).
- **Plumb:** 0.0000 mm lateral offset over 130.4 mm = 0.000 deg (supply, cutting wire and front tangent of the 608-2RS all at X=165, Y=195).
- **Y throat (cutting wire to return wire):** 46.2 mm, +24.2 mm (2.1x) over the old 22 mm. Net clear material behind the cut is 44.5 mm.
- **Travel:** Y 40..130 (90 mm, unchanged); X 63..267 (204 mm), 83..247 (164 mm) with an 80 mm wide blank.
- **Z:** return wire at Z=6.5; J-arm top Z=27.5; 57.5 mm clear under the blank; nozzle tip Z=95.0; cut height shelf to tip 31 mm; max blank thickness 28 mm (26 mm if fully submerged to waterline Z=90).
- **Usable workpiece envelope:** about 204 (X) × 44.5 (Y behind wire, about 40 for a closed contour) × 26 to 28 (Z) mm. Round 60 or 80 mm blanks do NOT fit; strips or laminations wide in X do.
- **Min gaps (mm):** stem to rim lip 0.30; J-arm to tank floor 0.93; return wire to rim 5.14; blank rear edge to return wire 4.04 (c_y=130); spool to 08 stem 5.0; spool to plate 10 6.9; yoke to corner plates 9.0; spool to take-up spool 24.4.
- **Print notes:** 09b qty 2 (one spare), 09d qty 2. the print coordinator handles print time and queue estimates. Spool dims (48 flange x 32 wide, bore 10) are assumed; MK8 thread length (6.0 assumed) must be measured.
- **Side profile drawing:** BTwire_feed_side_profile.pngBT.
""".replace('BT',BT)
md=md.replace('## Preview Renders (Visually Verified)', add+'\n## Preview Renders (Visually Verified)')
md=md.replace('- '+BT+'project files'+BT,'- '+BT+'project files'+BT+'\n- '+BT+'project files'+BT)
open('MANIFEST.md','w').write(md)
