import os
import sys

HERE = os.getcwd()
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "challenge"))

from PIL import Image
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
img=Image.open("moonlight.png").convert("RGB")
W,H=img.size
px=list(img.getdata())
# read LSB of R channel
bits=''.join(str(px[i][0]&1) for i in range(W*H))
plen=int(bits[:16],2)
data=bits[16:16+plen*8]
payload=bytes(int(data[i:i+8],2) for i in range(0,len(data),8))
iv,ct=payload[:16],payload[16:]
# assemble passphrase from metadata hint + dimensions
# metadata Author = "vaultcorp-????-moonlight"; ???? = WxH
passphrase=f"vaultcorp-{W}x{H}-moonlight".encode()
key=hashlib.sha256(passphrase).digest()
print("passphrase:",passphrase.decode())
pt=unpad(AES.new(key,AES.MODE_CBC,iv).decrypt(ct),16)
print("decrypted:",pt.decode())
# show metadata decoy
print("--- metadata ---")
for k,v in img.info.items(): print(k,"=",v)
