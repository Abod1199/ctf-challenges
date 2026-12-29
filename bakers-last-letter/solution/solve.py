import os
import sys

HERE = os.getcwd()
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "challenge"))

import base64
STD   = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
ALPHA = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+/"
c = "ZFTqVh3pOF6dFZBpV1joWZRcL5SnHhPcVJDrEdnr"      # transcribed from note.png
s = c[::-1]                                          # read it backwards
s = base64.b64decode(s.translate(str.maketrans(ALPHA, STD))).decode()  # custom-alphabet Base64
print("".join(chr((ord(ch)-97-7)%26+97) if ch.islower() else ch for ch in s))  # Caesar -7
