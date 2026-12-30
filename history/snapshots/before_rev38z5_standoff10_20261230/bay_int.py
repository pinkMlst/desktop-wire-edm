src=open('_bay34.py').read()
body=src[src.index('# bay outer'):]
p='rev33_parts.py'; s=open(p).read()
assert 'bay_base' not in s
n1=s.count('    return m\ndef build_15b():')
s=s.replace('    return m\ndef build_15b():','    return bay_base(m)\ndef build_15b():',1)
s=s.replace('    return UE.lid(vents)\n','    return bay_lid(UE.lid(vents))\n',1)
s=s+"\n# ------------------------------------------------------------------ Rev 3.4: 12 V dual-post distribution bay on the -X side of the Uno enclosure\nfrom r3_lib import _ccw\n"+body
open(p,'w').write(s)
print(n1)
