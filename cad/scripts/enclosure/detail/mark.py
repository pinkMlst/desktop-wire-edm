
from PIL import Image, ImageDraw
im = Image.open("project files").convert("RGB")
d = ImageDraw.Draw(im)
for (x, y) in [(746.3, 204.4), (670.2, 204.4), (675.9, 334.5), (608.6, 293.3)]:
    X = 1330 + x; Y = 1700 - (60 + y)
    d.ellipse((X-8, Y-8, X+8, Y+8), outline=(255, 0, 255), width=3)
im.crop((1300, 900, 2600, 1700)).save("project files")
