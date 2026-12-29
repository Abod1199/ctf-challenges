import os
import sys

HERE = os.getcwd()
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "challenge"))

from PIL import Image

img = Image.open("palette.png").convert("RGB")
SQ = 80
out = b""
for y in range(SQ // 2, img.height, SQ):        # sample the centre of each square
    for x in range(SQ // 2, img.width, SQ):
        r, g, b = img.getpixel((x, y))
        if (r, g, b) == (255, 255, 255):       # empty slot at the end
            continue
        out += bytes([r, g, b])
print(out.rstrip(b"\x00").decode())
