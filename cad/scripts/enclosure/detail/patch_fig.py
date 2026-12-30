p='figure_ld114.py'
s=open(p).read()
old = 'lab(ax, px, (90, 382, 124), (200, 60), "Counterbore 4.2 deep,\\n3.0 web, boss face Y 377.0", color="#b02a2a", fs=12.5)'
print('found', old in s)
s = s.replace(old, 'lab(ax, px, (90, 382.1, 124), (1010, 90), "Counterbore 4.2 deep,\\n3.0 web, boss face Y 377.0", color="#b02a2a", fs=12.5)')
s = s.replace('lab(ax, px, (90, 370.0, 124), (1050, 120), "M3x10 tip Y 370.0", color="#0b4f8a", fs=12.5)', 'lab(ax, px, (90, 370.0, 124), (1010, 200), "M3x10 tip Y 370.0", color="#0b4f8a", fs=12.5)')
s = s.replace('lab(ax, px, (90, 360.3, 110), (200, 600), "Pico Y 360.3", color="#1f6f4a", fs=12.5)', 'lab(ax, px, (90, 360.3, 110), (180, 560), "Pico Y 360.3", color="#1f6f4a", fs=12.5)')
open(p,'w').write(s)
