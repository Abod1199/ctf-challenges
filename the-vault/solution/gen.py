import os, random, io
from PIL import Image, ImageDraw, ImageFont, PngImagePlugin

FLAG  = "flag{x0r_h34d3rs_4nd_f00t3rs_t3ll_4ll}"
DECOY = "flag{x0r_v4ult_cr4ck3d_0p3n}"
KEYLEN = 24
random.seed(404)
KEY = bytes(random.randrange(256) for _ in range(KEYLEN))

def make_png(pad):
    W, H = 800, 400
    img = Image.new("RGB", (W, H), (18, 22, 30))
    d = ImageDraw.Draw(img)
    for _ in range(900):                                 # starfield noise
        x, y = random.randrange(W), random.randrange(H)
        c = random.randint(60, 160); d.point((x, y), fill=(c, c, c + 20))
    big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 46)
    mono = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 28)
    d.text((W/2, 110), "THE VAULT IS OPEN", font=big, fill=(230, 200, 90), anchor="mm")
    d.text((W/2, 190), DECOY, font=mono, fill=(120, 220, 160), anchor="mm")
    # real flag: 1 step brighter than the background in the red channel only -> invisible
    hid = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 30)
    tmp = Image.new("L", (W, H), 0)
    ImageDraw.Draw(tmp).text((W/2, 315), FLAG, font=hid, fill=255, anchor="mm")
    px, m = img.load(), tmp.load()
    for y in range(H):
        for x in range(W):
            if m[x, y] > 127 and px[x, y] == (18, 22, 30):
                px[x, y] = (19, 22, 30)
    info = PngImagePlugin.PngInfo()
    info.add_text("Software", "VaultExport 2.1" + " " * pad)           # pad tunes file length
    buf = io.BytesIO(); img.save(buf, "PNG", pnginfo=info)
    return buf.getvalue()

# choose padding so the 12 known IEND bytes cover key positions 16..23
for pad in range(0, 48):
    random.seed(405); png = make_png(pad)
    s = (len(png) - 12) % KEYLEN
    if 12 <= s <= 14: break
print("pad", pad, "len", len(png), "end start pos", s)
assert png[:16] == bytes.fromhex("89504e470d0a1a0a0000000d49484452")
assert png[-12:] == bytes.fromhex("0000000049454e44ae426082")
open("original.png", "wb").write(png)
enc = bytes(b ^ KEY[i % KEYLEN] for i, b in enumerate(png))
open("vault.bin", "wb").write(enc)
print("key", KEY.hex())
