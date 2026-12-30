p='compose_drawing.py'
s=open(p).read()
a=s.index("cols = [")
b=s.index("for i, col in enumerate(cols):")
new='''cols = [
 ['Dimensions (mm)',
  'Outside: 176.0 wide (X 62.0..238.0) x 82.0 tall (Z 64.0..146.0)',
  'Depth: back Y 342.4 to rim Y 381.4 = 39.0; lid outer face Y 382.2',
  'Inside unchanged: X 62.8..237.2, Z 64.8..145.2, floor Y 343.2',
  'Walls, back plate, partitions, lid: 0.8 (was 2.8, 3.2, 2.4, 2.8)',
  'Partitions centred: A X 118.2..119.0, B X 175.2..176.0',
  'Mount pads inside back plate: 16.0 x 10.0 x 2.4 at 4 frame slots',
  '  (local thickness 3.2, same as the Rev 3.8q back plate)',
  'Lid lip 0.8 thick, 2.0 deep; PWM tabs 0.8; lid divider 0.8'],
 ['Mass and print',
  'Base 34.973 cm3 = 36.4 g; lid 12.299 cm3 = 12.8 g solid ABS',
  'Total 47.272 cm3 = 49.2 g solid ABS (1.04 g/cm3)',
  'Rev 3.8q solid: 119.80 + 44.96 cm3 = 171.4 g',
  'Print: base back plate on bed, lid outer face on bed',
  '  both sit flat, no supports needed',
  'Lid held on with tape or zip ties for the test',
  'PWM knob: no washer recess; 3.8 mm thread past the wall',
  '  about 1.4 mm past the washer + nut (2.4 together)'],
 ['Changed from Rev 3.8q',
  'Outer faces moved inward; interior faces, boards, standoffs,',
  '  mount slots, cable notches, vents, PWM hole kept in place',
  '4 lid screw bosses and 4 lid screw holes removed',
  'Busbar: inward dia 12 bosses and counterbores removed',
  '  plain dia 3.3 holes; bolt heads sit on the outer face',
  'Back face is 2.4 behind the Rev 3.8q back face (Y 340),',
  '  so on the frame the base sits 2.4 mm off the columns',
  ''],
]
'''
s=s[:a]+new+s[b:]
s=s.replace("x = 70 + i*530", "x = 70 + i*1060")
open(p,'w').write(s)
