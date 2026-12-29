"""Solver for Eggs."""
import base64
import zipfile
from pathlib import Path

FILES = Path(__file__).resolve().parent.parent / "challenge"

# Symbols printed by Alt+1 to Alt+31 on code page 437
ALT_CODES = "☺☻♥♦♣♠•◘○◙♂♀♪♫☼►◄↕‼¶§▬↨↑↓→←∟↔▲▼"


def twin_hex_decode(text):
    out = []
    for i in range(0, len(text), 3):
        high, low = divmod(int(text[i:i + 3], 36), 96)
        out.append(chr(high + 32) + chr(low + 32))
    return "".join(out)


def rot47(text):
    return "".join(
        chr(33 + (ord(c) - 33 + 47) % 94) if 33 <= ord(c) <= 126 else c for c in text
    )


def alt_codes_to_letters(text):
    return "".join(chr(64 + ALT_CODES.index(c) + 1) for c in text)


with zipfile.ZipFile(FILES / "flag.zip") as archive:
    ciphertext = archive.read("Flag.txt").decode().strip()

layer1 = twin_hex_decode(ciphertext)
print("Twin Hex:", layer1)

layer2 = base64.b64decode(layer1).decode("utf-8")
print("Base64:  ", layer2)

first, _, middle, _, last = layer2.split(" ")
flag = (
    base64.b64decode(first).decode()
    + rot47(middle)
    + alt_codes_to_letters(last).title()
    + "}"
)
print(flag)
