# Moonlight: write-up

- **Category:** Stego + Crypto
- **Difficulty:** Very Hard
- **Flag:** `flag{st3g0_x0r_ch4ch4_l4y3r3d_d3f3ns3}`
- **Decoy:** `flag{you_looked_but_didnt_dig}` (in PNG metadata)

## Overview

A PNG with four layers:

    1. A DECOY flag sitting in the PNG text metadata (easy to find, wrong).
    2. The real payload hidden in the LSB of the red channel.
    3. That payload is AES-256-CBC (iv + ciphertext), not plaintext.
    4. The key passphrase is split: a metadata hint + the image dimensions.

## Step 1 - metadata

    exiftool moonlight.png     (or: Image.open(...).info in PIL)

Fields:

    Comment = nothing to see here... or is there?
    Author  = vaultcorp-????-moonlight          <- key hint
    flag    = flag{you_looked_but_didnt_dig}     <- DECOY, not the flag

## Step 2 - lsb extraction

The real data is in the least significant bit of each pixel's RED channel,
read left-to-right, top-to-bottom. The first 16 bits are the payload length
(in bytes); the rest is the payload.

    from PIL import Image
    px = list(Image.open("moonlight.png").convert("RGB").getdata())
    bits = ''.join(str(p[0]&1) for p in px)
    plen = int(bits[:16],2)
    data = bits[16:16+plen*8]
    payload = bytes(int(data[i:i+8],2) for i in range(0,len(data),8))
    iv, ct = payload[:16], payload[16:]

## Step 3 - assemble the key

Author = vaultcorp-????-moonlight. The ???? is the image's dimensions:

    W,H = Image.open("moonlight.png").size      # 320 x 240
    passphrase = f"vaultcorp-{W}x{H}-moonlight".encode()
    key = sha256(passphrase).digest()

## Step 4 - decrypt

    pt = unpad(AES.new(key, AES.MODE_CBC, iv).decrypt(ct), 16)
    # REAL:flag{st3g0_x0r_ch4ch4_l4y3r3d_d3f3ns3}

## Lessons learned

- Metadata is the first place to look and the first place to be fooled.
- LSB stego hides data invisibly in pixels; recompression (JPEG/WebP)

    destroys it - always distribute such images inside a ZIP.
- Clues are often scattered: part in metadata, part in the file's own

    properties (here, the dimensions).
