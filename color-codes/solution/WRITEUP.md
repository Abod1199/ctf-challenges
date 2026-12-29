# Color Codes: write-up

- **Category:** Crypto
- **Difficulty:** Easy
- **Flag:** `flag{c0l0rs_sp34k_l0ud3r_th4n_w0rds}`

## The idea

Every pixel in an RGB image is stored as three numbers: Red, Green, Blue.
Each number is one byte, so it ranges from 0 to 255.

ASCII characters are also one byte each, and printable ASCII lives between
32 and 126. That means a single color can hold three ASCII characters:

    color (102, 108, 97)  ->  chr(102) chr(108) chr(97)  ->  "f" "l" "a"

The image is just the flag written as colors, three characters per square,
read left-to-right, top-to-bottom.

Why the colors look dull: printable ASCII sits between 32 and 126, so every
channel is in the low-to-middle range. That makes all the squares look like
greyish, muted greens and purples, which is itself a hint that the colors are
not random.

## Solving it

Step 1 - Read the color values

    Open palette.png in any tool that shows exact pixel values:
      - GIMP   : Color Picker tool (O) -> click a square -> read RGB
      - Online : imagecolorpicker.com, or a similar site
      - Python : see the script at the end

    Do not trust your eyes or a screenshot. A value that is off by one
    turns into a completely different character.

Step 2 - Collect all 12 squares

     #  |  R,   G,   B   | Characters
    ----+----------------+-----------
     1  | 102, 108,  97  |   fla
     2  | 103, 123,  99  |   g{c
     3  |  48, 108,  48  |   0l0
     4  | 114, 115,  95  |   rs_
     5  | 115, 112,  51  |   sp3
     6  |  52, 107,  95  |   4k_
     7  | 108,  48, 117  |   l0u
     8  | 100,  51, 114  |   d3r
     9  |  95, 116, 104  |   _th
    10  |  52, 110,  95  |   4n_
    11  | 119,  48, 114  |   w0r
    12  | 100, 115, 125  |   ds}

Step 3 - Convert decimal to ASCII

    Paste all the numbers into CyberChef with "From Decimal"
    (delimiter: Space or Comma):

    102 108 97 103 123 99 48 108 48 114 115 95 115 112 51 52 107 95
    108 48 117 100 51 114 95 116 104 52 110 95 119 48 114 100 115 125

    Result: flag{c0l0rs_sp34k_l0ud3r_th4n_w0rds}

## SOLVER SCRIPT (Python)

    from PIL import Image

    img = Image.open("palette.png").convert("RGB")
    SQ = 80  # each square is 80x80 px
    out = b""
    for y in range(SQ // 2, img.height, SQ):      # centre of each square
        for x in range(SQ // 2, img.width, SQ):
            out += bytes(img.getpixel((x, y)))
    print(out.rstrip(b"\x00").decode())

## Lessons learned

- Data can be hidden in plain sight: the "encryption" here is only an

    encoding.
- When a challenge gives you colors, think about the raw numbers behind

    them, not how they look.
- Always extract exact values with a tool. Human eyes and AI vision only

    estimate colors.
