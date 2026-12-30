from PIL import Image, ImageDraw, ImageFont
P='project files'
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(sz, b=False): return ImageFont.truetype(FB if b else F, sz)
W = 3300
sheet = Image.new('RGB', (W, 3000), 'white')
d = ImageDraw.Draw(sheet)
d.text((70, 55), 'PROTOTYPE: thin ABS concept enclosure (from Rev 3.8q r3_17a / r3_17b)', font=font(64, True), fill=(20,20,20))
d.text((70, 140), 'Wire EDM unified 3-board enclosure. One 0.8 mm extrusion line everywhere. Interior faces unchanged. Not the canonical enclosure. Not sent to print.', font=font(38), fill=(60,60,60))
d.line([70, 200, W-70, 200], fill=(40,40,40), width=3)

def place(name, x, y, w, caption):
    im = Image.open(P+'panel_'+name+'.png').convert('RGB')
    s = w / im.width
    im = im.resize((w, int(im.height*s)), Image.LANCZOS)
    sheet.paste(im, (x, y))
    d.text((x, y + im.height + 10), caption, font=font(36, True), fill=(20,20,20))
    return im.height

h1 = place('base_iso', 80, 240, 1500, 'Base, isometric into the open front (back plate on the bed when printed)')
h2 = place('lid_iso', 1720, 240, 1500, 'Lid, isometric of the outer face with vents and busbar holes')
y2 = 240 + max(h1, h2) + 100
h3 = place('base_front', 80, y2, 1500, 'Base, front view: 4 mount pads, 12 board standoffs, no lid screw bosses')
h4 = place('lid_inside', 1720, y2, 1500, 'Lid, inside view: 0.8 lip, thin PWM tabs, lid screw holes filled')

ny = y2 + max(h3, h4) + 110
d.line([70, ny-30, W-70, ny-30], fill=(40,40,40), width=2)
cols = [
 ['Dimensions (mm)',
  'Outside: 176.0 wide (X 62.0..238.0) x 82.0 tall (Z 64.0..146.0)',
  'Depth: back Y 342.4 to rim Y 381.4 = 39.0; lid outer Y 382.2',
  'Inside unchanged: X 62.8..237.2, Z 64.8..145.2, floor Y 343.2',
  'Walls, back plate, partitions, lid: 0.8 (was 2.8, 3.2, 2.4, 2.8)',
  'Partitions centred: A X 118.2..119.0, B X 175.2..176.0',
  'Mount pads inside back: 16.0 x 10.0 x 2.4 at the 4 frame slots',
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
for i, col in enumerate(cols):
    x = 70 + i*1060
    for j, line in enumerate(col):
        d.text((x, ny + j*48), line, font=font(33, j == 0), fill=(20,20,20) if j == 0 else (45,45,45))
bottom = ny + 10*48 + 50
sheet = sheet.crop((0, 0, W, bottom))
d = ImageDraw.Draw(sheet)
d.rectangle([30, 30, W-30, bottom-30], outline=(40,40,40), width=4)
sheet.save(P+'prototype_thin_abs_enclosure_drawing.png')
sheet.save(P+'prototype_thin_abs_enclosure_drawing.pdf', resolution=200)
print(sheet.size)
