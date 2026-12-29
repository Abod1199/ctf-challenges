import os

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "challenge"))

import itertools, gmpy2
from math import gcd
from Crypto.PublicKey import RSA
from Crypto.Util.number import long_to_bytes

K, C = {}, {}
for a in range(1, 9):
    k = RSA.import_key(open(f"agent{a}.pem").read())
    K[a] = (k.n, k.e)
    C[a] = int.from_bytes(open(f"agent{a}.enc", "rb").read(), "big")
    print(f"agent{a}: e={k.e} n bits={k.n.bit_length()}")

# Stage 1: shared prime via pairwise gcd
for a, b in itertools.combinations(K, 2):
    g = gcd(K[a][0], K[b][0])
    if g > 1:
        print(f"\nagents {a} & {b} share a prime!")
        for x in (a, b):
            n, e = K[x]; p = g; q = n // p
            d = pow(e, -1, (p - 1) * (q - 1))
            print(f"  agent{x}:", long_to_bytes(pow(C[x], d, n)))

# Stage 2: Hastad broadcast on the e=3 agents
three = [a for a in K if K[a][1] == 3]
N = 1
for a in three: N *= K[a][0]
x = 0
for a in three:
    n = K[a][0]; Ni = N // n
    x += C[a] * Ni * pow(Ni, -1, n)
x %= N
m, exact = gmpy2.iroot(x, 3)
print(f"\nHastad on agents {three}: exact cube root = {exact}")
print(" ", long_to_bytes(int(m)))
# sanity: single-ciphertext cube root must NOT work
print("  single cube root works?", gmpy2.iroot(C[2], 3)[1])
