import os
import sys

HERE = os.getcwd()
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "challenge"))

import re,sys,hashlib
from sympy.ntheory import discrete_log
from sympy import factorint
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
b=open("capture.pcap",'rb').read()
# take the LEGACY session: the last GROUP/PUB A/PUB B/DATA lines
g=lambda pat: re.findall(pat,b)[-1].decode()
p=int(g(rb'GROUP p=([0-9a-f]+)'),16); G=int(g(rb'GROUP p=[0-9a-f]+ g=([0-9a-f]+)'),16)
A=int(g(rb'PUB A=([0-9a-f]+)'),16); B=int(g(rb'PUB B=([0-9a-f]+)'),16)
iv=bytes.fromhex(g(rb'DATA iv=([0-9a-f]+)')); ct=bytes.fromhex(g(rb'DATA iv=[0-9a-f]+ ct=([0-9a-f]+)'))
print("p bits",p.bit_length(),"g",G,"largest factor of p-1 bits",max(factorint(p-1)).bit_length())
a=discrete_log(p,A,G); assert pow(G,a,p)==A
key=hashlib.sha256(pow(B,a,p).to_bytes((p.bit_length()+7)//8,'big')).digest()
print(unpad(AES.new(key,AES.MODE_CBC,iv).decrypt(ct),16).decode())
