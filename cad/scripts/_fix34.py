p='build_rev3.py'; L=open(p).read().split('\n')
assert L[52]=='    return m' and L[53].strip().startswith('m -= tear_z'), (L[52],L[53])
L[52],L[53]=L[53],L[52]
open(p,'w').write('\n'.join(L))
