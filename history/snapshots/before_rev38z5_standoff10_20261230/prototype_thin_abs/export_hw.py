import sys, os; sys.path.insert(0,'project files')
import enclosure37_unified as E
from r3_lib import to_tm
P='project files'; os.makedirs(P, exist_ok=True)
for nm,(m,c,_) in E.pwm_hardware().items():
    to_tm(m).export(P+nm+'.stl'); print(nm, c)
