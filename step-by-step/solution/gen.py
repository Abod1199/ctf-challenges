import base64, random, itertools
from PIL import Image, ImageDraw

KEY   = "PETRAROSE"
FLAG  = "flag{gl1phs_4nd_l13s_c4nt_st0p_m3}"
DECOY = "flag{n1c3_try_but_y0ur_41_l13d_t0_y0u}"
DECOY_BYTE = 0x5A
MSG = ("WHEN THE TOWN SLEEPS THE OLD WATCHMAN WALKS ALONG THE WALL AND COUNTS THE "
       "STARS ABOVE THE GATE HE NEVER SPEAKS TO ANYONE BUT HE LEAVES SMALL SIGNS FOR "
       "THOSE WHO KNOW HOW TO READ THEM IF YOU CAN READ THIS THEN THE KEY IS PETRAROSE")

# ---------- Lock 1: invented glyph alphabet ----------
random.seed(2026)
pts = [(x, y) for y in range(3) for x in range(3)]
segs = [(a, b) for a, b in itertools.combinations(pts, 2)
        if max(abs(a[0]-b[0]), abs(a[1]-b[1])) == 1]           # neighbours incl. diagonals
glyphs = []
while len(glyphs) < 26:
    g = frozenset(random.sample(segs, random.randint(2, 4)))
    if all(len(g ^ h) >= 3 for h in glyphs):                   # every pair differs by >= 3 strokes
        glyphs.append(g)
ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
order = list(ABC); random.shuffle(order)                       # letter -> glyph is a random substitution
G = {order[i]: glyphs[i] for i in range(26)}

S, PAD, GAPW = 36, 18, 34
words = MSG.split()
lines, cur = [], []
for w in words:                                                # wrap into lines
    if sum(len(x) for x in cur + [w]) * (S + PAD) + len(cur) * GAPW > 1300: lines.append(cur); cur = []
    cur.append(w)
lines.append(cur)
img = Image.new("RGB", (1400, 70 + len(lines) * 80), (245, 241, 230))
d = ImageDraw.Draw(img)
y = 40
for line in lines:
    x = 40
    for w in line:
        for ch in w:
            d.rectangle([x - 7, y - 7, x + S + 7, y + S + 7], outline=(200, 192, 175), width=1)
            for gx in range(3):
                for gy in range(3):
                    cx, cy = x + gx*S/2, y + gy*S/2
                    d.ellipse([cx - 1.5, cy - 1.5, cx + 1.5, cy + 1.5], fill=(205, 198, 182))
            for (a, b) in G[ch]:
                d.line([(x + a[0]*S/2, y + a[1]*S/2), (x + b[0]*S/2, y + b[1]*S/2)], fill=(30, 30, 40), width=3)
            x += S + PAD
        x += GAPW
    y += 80
img.save("stage1.png")

# ---------- Lock 2: Beaufort with KEY ----------
def beaufort(text, key):
    out, i = "", 0
    for c in text:
        if c.isalpha(): out += chr((ord(key[i % len(key)]) - ord(c)) % 26 + 65); i += 1
        else: out += c
    return out

# ---------- Lock 3/4: decoy (single byte) + real (repeating KEY) -> hex -> Base32 ----------
decoy_part = bytes(b ^ DECOY_BYTE for b in DECOY.encode())
real_part  = bytes(b ^ ord(KEY[i % len(KEY)]) for i, b in enumerate(FLAG.encode()))
blob = (decoy_part + real_part).hex()
b32 = base64.b32encode(blob.encode()).decode()
open("stage2.txt", "w").write(beaufort(b32, KEY) + "\n")

if __name__ == "__main__":
    print("lines:", len(lines), "glyph letters:", sum(c.isalpha() for c in MSG))
    print("blob:", blob)
