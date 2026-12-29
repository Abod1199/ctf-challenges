import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from gen import s3 as CIPHER
random.seed(1977)
W, H = 1000, 560
img = Image.new("RGB", (W, H), (233, 218, 184))
px = img.load()
for y in range(H):                       # paper grain
    for x in range(W):
        n = random.randint(-10, 10)
        r, g, b = px[x, y]; px[x, y] = (r+n, g+n, b+n)
d = ImageDraw.Draw(img)
for _ in range(6):                       # coffee/flour stains
    cx, cy, rr = random.randint(0, W), random.randint(0, H), random.randint(30, 90)
    d.ellipse([cx-rr, cy-rr, cx+rr, cy+rr], outline=(205, 185, 145), width=3)
for y in range(150, H, 58):               # ruled lines
    d.line([(40, y), (W-40, y)], fill=(180, 190, 210), width=1)

FONT = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Regular.ttf"
ink = (52, 38, 28)
def scrawl(text, x, y, size, jitter=3, rot=6):
    f = ImageFont.truetype(FONT, size)
    for ch in text:
        w = int(d.textlength(ch, font=f)) + 4
        tile = Image.new("RGBA", (w + 20, size + 30), (0, 0, 0, 0))
        ImageDraw.Draw(tile).text((10, 10), ch, font=f, fill=ink + (255,))
        tile = tile.rotate(random.uniform(-rot, rot), resample=Image.BICUBIC)
        img.paste(tile, (x + random.randint(-1, 1), y + random.randint(-jitter, jitter)), tile)
        x += w + random.randint(-2, 2)
    return x

scrawl("For my grandchildren -", 60, 40, 40)
half = len(CIPHER) // 2
scrawl(CIPHER[:half], 70, 175, 54, jitter=4)
scrawl(CIPHER[half:], 70, 290, 54, jitter=4)
scrawl("- K.", 820, 430, 44)
img = img.rotate(-1.5, resample=Image.BICUBIC, fillcolor=(40, 30, 20)).filter(ImageFilter.GaussianBlur(0.6))
img.save("note.png")
print(CIPHER)
