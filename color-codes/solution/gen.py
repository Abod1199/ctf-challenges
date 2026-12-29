from PIL import Image, ImageDraw

FLAG = "flag{c0l0rs_sp34k_l0ud3r_th4n_w0rds}"
data = FLAG.encode()
while len(data) % 3:
    data += b"\x00"  # pad with null bytes

SQ = 80          # square size
COLS = 4
pixels = [tuple(data[i:i+3]) for i in range(0, len(data), 3)]
rows = (len(pixels) + COLS - 1) // COLS

img = Image.new("RGB", (COLS * SQ, rows * SQ), (255, 255, 255))
d = ImageDraw.Draw(img)
for i, rgb in enumerate(pixels):
    x, y = (i % COLS) * SQ, (i // COLS) * SQ
    d.rectangle([x, y, x + SQ - 1, y + SQ - 1], fill=rgb)

img.save("palette.png")
print(len(pixels), "squares,", rows, "rows")
