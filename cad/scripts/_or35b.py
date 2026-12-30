import sys; sys.path.insert(0,".")
import build_rev3 as B
from r3_lib import *
eng=to_tm(B.build_08d())
t,_=B._orient(eng,"yrear"); t.export("/tmp/o35r.stl")
print(t.bounds.round(1).tolist())
