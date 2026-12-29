import os
import sys

HERE = os.getcwd()
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "challenge"))

import struct, zlib
enc = open("vault.bin", "rb").read()
HEAD = bytes.fromhex("89504e470d0a1a0a0000000d49484452")   # PNG signature + IHDR length/type
TAIL = bytes.fromhex("0000000049454e44ae426082")           # IEND chunk
n = len(enc)

for L in range(1, 41):
    key = [None] * L; ok = True
    for off, known in ((0, HEAD), (n - len(TAIL), TAIL)):
        for i, b in enumerate(known):
            k = enc[off + i] ^ b; p = (off + i) % L
            if key[p] is not None and key[p] != k: ok = False
            key[p] = k
    if not ok or None in key: continue
    key = bytes(key)
    dec = bytes(b ^ key[i % L] for i, b in enumerate(enc))
    w, h = struct.unpack(">II", dec[16:24])
    crc_ok = zlib.crc32(dec[12:29]) == struct.unpack(">I", dec[29:33])[0]
    print(f"L={L:2d} width={w} height={h} IHDR CRC ok={crc_ok}")
    if crc_ok:
        open(os.path.join(HERE, "decrypted.png"), "wb").write(dec); print("key:", key.hex()); print("saved decrypted.png - view red bit plane 0 for the flag"); break
