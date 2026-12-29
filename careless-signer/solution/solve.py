import os
import sys

HERE = os.getcwd()
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "challenge"))

import json,sys,hashlib
from fpylll import IntegerMatrix, LLL, BKZ
from fpylll.algorithms.bkz2 import BKZReduction
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
j=json.load(open("signatures.json")); S=j['signatures']
n=0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
P=2**256-2**32-977; Gx=0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798; Gy=0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
def add(A,B):
    if A is None: return B
    if B is None: return A
    if A[0]==B[0] and (A[1]+B[1])%P==0: return None
    l=((3*A[0]*A[0])*pow(2*A[1],-1,P) if A==B else (B[1]-A[1])*pow(B[0]-A[0],-1,P))%P
    x=(l*l-A[0]-B[0])%P; return (x,(l*(A[0]-x)-A[1])%P)
def mul(k,Pt):
    R=None
    while k:
        if k&1: R=add(R,Pt)
        Pt=add(Pt,Pt); k>>=1
    return R
Q=(int(j['Q_x']) if isinstance(j['Q_x'],int) else int(j['Q_x'],0), int(j['Q_y']) if isinstance(j['Q_y'],int) else int(j['Q_y'],0))
ks=[]
a=[pow(s['s'],-1,n)*s['r']%n for s in S]; b=[pow(s['s'],-1,n)*s['h']%n for s in S]
def attack(m,L,block):
    K=2**(256-L); a0i=pow(a[0],-1,n)
    c=[a[i]*a0i%n for i in range(m)]; w=[(b[i]-c[i]*b[0])%n for i in range(m)]
    M=IntegerMatrix(m+1,m+1)
    M[0,0]=1
    for i in range(1,m): M[0,i]=c[i]; M[i,i]=n; M[m,i]=w[i]
    M[m,m]=K
    LLL.reduction(M)
    if block: BKZ.reduction(M, BKZ.Param(block_size=block, max_loops=6, flags=BKZ.MAX_LOOPS|BKZ.AUTO_ABORT))
    for r in range(M.nrows):
        row=[M[r,i] for i in range(m+1)]
        if abs(row[m])==K:
            for k0 in (row[0],-row[0]):
                d=(k0-b[0])*a0i%n
                if mul(d,(Gx,Gy))==Q: return d
for L,m,blk in ((6,90,0),(6,90,20),(6,90,30)):
    d=attack(m,L,blk); print("L",L,"m",m,"BKZ",blk,"->",bool(d))
    if d: break
key=hashlib.sha256(d.to_bytes(32,'big')).digest()
print(unpad(AES.new(key,AES.MODE_CBC,bytes.fromhex(j['aes']['iv'])).decrypt(bytes.fromhex(j['aes']['ct'])),16).decode())
