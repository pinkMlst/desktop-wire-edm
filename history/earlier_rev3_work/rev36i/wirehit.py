
import sys
sys.path.insert(0,'project files')
import scene_rev3 as S, build_rev3 as B
sc=S.build(variant='plate')
hit=sc['p08c'].man ^ sc['wire_sup_carr'].man
print('vol', hit.volume(), 'bounds', hit.bounding_box())
print('wire bounds', sc['wire_sup_carr'].man.bounding_box())
# compare archived pre fix
import r3_lib as L
