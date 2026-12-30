import sys
sys.path.insert(0,'project files'); sys.path.insert(0,'project files')
import trimesh, enclosure37_unified as E, boards
for f in ['r3_17a_unified_enclosure_base_x1','r3_17b_unified_enclosure_lid_x1']:
    m=trimesh.load(E.OUTD+f+'.stl'); print(f, m.bounds.round(2).tolist(), m.is_watertight, m.body_count)
print('RIM',E.RIM,'YLID',E.Y_LID)
for k,items in boards.all_boards().items():
  for n,m,c in items:
    if k=='logic': print(n, m.bounds.round(2).tolist())
