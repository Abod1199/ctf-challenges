import os, random
from Crypto.Util.number import getPrime, bytes_to_long, long_to_bytes
from Crypto.PublicKey import RSA

random.seed(5); BITS = 512                    # primes of 512 bits -> 1024-bit moduli
DECOY = "flag{sh4r3d_pr1m3s_br0k3_th3_c0d3}"
FLAG  = "flag{h4st4d_br04dc4st_c4ught_y0u}"
MSG = {
 3: f"Agent 3 report: vault code confirmed. {DECOY} P.S. real orders went to 2, 5 and 7 - same words.",
 6: "Agent 6: nothing to report. Weather is fine in Amman. Coffee is still bad.",
}
ORDERS = f"ORDERS: meet at the citadel at dawn and bring the old key. {FLAG}"

def prime_for_e3():
    while True:
        p = getPrime(BITS)
        if p % 3 == 2: return p              # so gcd(3, p-1) = 1

shared = getPrime(BITS)
keys = {}
for a in range(1, 9):
    if a in (3, 6):
        p, q, e = shared, getPrime(BITS), 65537
    elif a in (2, 5, 7):
        p, q, e = prime_for_e3(), prime_for_e3(), 3
    else:
        p, q, e = getPrime(BITS), getPrime(BITS), 65537
    keys[a] = (p, q, e, p * q)

for a, (p, q, e, n) in keys.items():
    if a in MSG:        m = bytes_to_long(MSG[a].encode())
    elif a in (2, 5, 7): m = bytes_to_long(ORDERS.encode())
    else:               m = bytes_to_long(os.urandom(100))
    assert m < n
    c = pow(m, e, n)
    open(f"files/agent{a}.pem", "wb").write(RSA.construct((n, e)).export_key())
    open(f"files/agent{a}.enc", "wb").write(c.to_bytes(128, "big"))

mo = bytes_to_long(ORDERS.encode())
print("orders bytes", len(ORDERS), "m^3 bits", (mo**3).bit_length(), "n bits", keys[2][3].bit_length())
print("msg3 bytes", len(MSG[3]))
