import os
import sys

HERE = os.getcwd()
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "challenge"))

import base64
KEY = "PETRAROSE"   # Lock 1: from the glyph message ("...THE KEY IS PETRAROSE")

# Lock 2: Beaufort  P = K - C
c = open("stage2.txt").read().strip()
out, i = "", 0
for ch in c:
    if ch.isalpha(): out += chr((ord(KEY[i % len(KEY)]) - ord(ch)) % 26 + 65); i += 1
    else: out += ch
# Lock 3: Base32 -> hex string -> bytes
data = bytes.fromhex(base64.b32decode(out).decode())

# Lock 4a: the obvious single-byte XOR brute force -> DECOY
for k in range(256):
    p = bytes(b ^ k for b in data)
    if p.startswith(b"flag{"):
        end = p.index(b"}") + 1
        print("single byte 0x%02x ->" % k, p[:end], "+ trailing junk:", p[end:end+12])
# Lock 4b: the rest is XORed with the key you already own
rest = data[end:]
print("repeating-key XOR ->", bytes(b ^ ord(KEY[i % len(KEY)]) for i, b in enumerate(rest)).decode())
