# The Vault: write-up

- **Category:** Crypto
- **Difficulty:** Medium
- **Flag:** `flag{x0r_h34d3rs_4nd_f00t3rs_t3ll_4ll}`
- **Decoy:** `flag{x0r_v4ult_cr4ck3d_0p3n}` (NOT the flag)

## The idea

vault.bin is a PNG image XORed with a repeating 24-byte key.
XOR has one big weakness: if you know any part of the original file, you
get the key at that position for free:

    ciphertext XOR known plaintext = key

Every PNG has fixed bytes at the beginning and at the end, so the file
format itself leaks the key. After decryption the image shows a big flag -
but that one is a decoy. The real flag is hidden in the least significant
bit of the red channel.

## Step 1 - look at the bytes

    file vault.bin              -> data (unknown, because it is encrypted)
    hexdump -C vault.bin | head
    hexdump -C vault.bin | tail

    First 16 bytes : a5 9f 4f 68 3d a0 5e c0 33 0a f5 23 4a 13 1a 33
    Last 12 bytes  : 03 5b 5e 61 01 06 d4 95 26 55 ed 2f
    File size      : 0x5ef8 = 24312 bytes

## Step 2 - known plaintext at the beginning

Every PNG begins with:

    89 50 4E 47 0D 0A 1A 0A   PNG signature
    00 00 00 0D               IHDR length (always 13)
    49 48 44 52               "IHDR"

XOR the first 16 encrypted bytes with these 16 known bytes:

    a5 XOR 89:  1010 0101
                1000 1001
                ---------
                0010 1100 = 2c

    CyberChef: From Hex -> XOR (key 89504e470d0a1a0a0000000d49484452, HEX)
               -> To Hex

    key[0..15] = 2c cf 01 2f 30 aa 44 ca 33 0a f5 2e 03 5b 5e 61

## Step 3 - find the key length

PNG data contains many 0x00 bytes, and 0x00 XOR key = key. So the key
itself shows up again and again in the ciphertext, always at the same
distance. In the hexdump, "0a f5" appears at 0x09 and again at 0x21:

    0x21 - 0x09 = 0x18 = 24   -> key length = 24

16 known bytes are not enough for a 24-byte key. 8 bytes are missing.

## Step 4 - known plaintext at the end

Every PNG ends with the IEND chunk:

    00 00 00 00 49 45 4E 44 AE 42 60 82

The last 12 bytes start at offset 24312 - 12 = 24300.
Their position inside the key:  24300 mod 24 = 12  -> key[12..23]

    03 5b 5e 61 01 06 d4 95 26 55 ed 2f

XOR 00 00 00 00 49 45 4e 44 ae 42 60 82

    = 03 5b 5e 61 48 43 9a d1 88 17 8d ad

key[12..15] = 03 5b 5e 61 matches what we found in step 2 -> the key
length 24 is confirmed.

Full key:

    2ccf012f30aa44ca330af52e035b5e6148439ad188178dad

(Alternative method: split the file into 24 columns (bytes i, i+24, i+48...).
The most common byte in each column is usually 0x00 XOR key, so it is the
key byte itself. Both methods give the same key.)

## Step 5 - decrypt

    CyberChef: open vault.bin -> XOR (full key, HEX) -> Render Image

The image says "THE VAULT IS OPEN" and shows flag{x0r_v4ult_cr4ck3d_0p3n}.
Submitting it fails. That flag is a decoy.

## Step 6 - look at every bit

How LSB hiding works:

    Each pixel has R, G, B values of 8 bits. Changing only the last bit
    (least significant bit) changes the value by 1, e.g. 18 -> 19. The eye
    cannot see that difference. Here the background is (18,22,30) and the
    hidden text is (19,22,30): red 18 = 00010010, red 19 = 00010011.

    If you show only bit 0 of the red channel as a black/white image (a
    "bit plane"), the hidden text appears clearly.

    CyberChef: ... -> View Bit Plane (Colour: Red, Bit: 0)
    or: stegsolve (Red plane 0), or GIMP -> Colors -> Levels

    Result: flag{x0r_h34d3rs_4nd_f00t3rs_t3ll_4ll}

## SOLVER SCRIPT (Python)

    from PIL import Image
    import io

    enc  = open("vault.bin", "rb").read()
    HEAD = bytes.fromhex("89504e470d0a1a0a0000000d49484452")
    TAIL = bytes.fromhex("0000000049454e44ae426082")
    L, n = 24, len(enc)

    key = [0] * L
    for i, b in enumerate(HEAD):
        key[i % L] = enc[i] ^ b
    for i, b in enumerate(TAIL):
        key[(n - 12 + i) % L] = enc[n - 12 + i] ^ b

    dec = bytes(b ^ key[i % L] for i, b in enumerate(enc))
    img = Image.open(io.BytesIO(dec)).convert("RGB")
    r = img.split()[0]
    r.point(lambda v: 255 if v & 1 else 0).save("red_bit0.png")

## Lessons learned

- XOR with a repeating key is weak: known file structures (headers and

    footers) leak the key.
- Zero bytes in the plaintext reveal the key directly and show its length.
- If the start is not enough, use other known parts of the file.
- The first flag you see is not always the real one. Hidden data can live

    in single bits.
