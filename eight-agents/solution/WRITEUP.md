# Eight Agents: write-up

- **Category:** Crypto
- **Difficulty:** Medium-Hard
- **Flag:** `flag{h4st4d_br04dc4st_c4ught_y0u}`
- **Decoy:** `flag{sh4r3d_pr1m3s_br0k3_th3_c0d3}` (NOT the flag)

## How rsa works (short version)

    1. Pick two large primes p and q.  n = p * q
    2. Public key  = (n, e)        usually e = 65537
    3. Private key = d = e^-1 mod (p-1)(q-1)
    4. Encrypt: c = m^e mod n      Decrypt: m = c^d mod n

RSA is safe only because finding p and q from n is extremely hard.

## Step 1 - inspect the keys

    for i in 1 2 3 4 5 6 7 8; do echo "agent$i:"; \
      openssl rsa -pubin -in agent$i.pem -text -noout | grep Exponent; done

    Agents 2, 5 and 7 use e = 3. Everyone else uses 65537.
    Keep that in mind.

## STEP 2 - SHARED PRIME (gcd)

How it works:

    If two keys were made with weak randomness, they can share a prime:
        n3 = p * q3      n6 = p * q6
    Then gcd(n3, n6) = p. Euclid's algorithm computes gcd in milliseconds,
    even for 1024-bit numbers - no factoring needed. (In 2012, researchers
    found thousands of real devices on the internet sharing primes.)

Script (no external libraries):

    import itertools, subprocess
    from math import gcd

    n = {}
    for a in range(1, 9):
        out = subprocess.run(["openssl", "rsa", "-pubin", "-in", f"agent{a}.pem",
                              "-modulus", "-noout"],
                             capture_output=True, text=True).stdout
        n[a] = int(out.strip().split("=")[1], 16)

    for a, b in itertools.combinations(n, 2):
        if gcd(n[a], n[b]) > 1:
            print(f"agent{a} and agent{b} share a prime!")

    Result: agent3 and agent6 share a prime.

## Step 3 - break agents 3 and 6

    p = gcd(n3, n6),  q = n / p,  phi = (p-1)(q-1),  d = pow(65537, -1, phi)
    m = pow(c, d, n)   where c = int.from_bytes(agentN.enc, "big")

    agent3: Agent 3 report: vault code confirmed.
            flag{sh4r3d_pr1m3s_br0k3_th3_c0d3}
            P.S. real orders went to 2, 5 and 7 - same words.
    agent6: Agent 6: nothing to report. Weather is fine in Amman.
            Coffee is still bad.

    The flag from agent 3 is a decoy. The P.S. points to agents 2, 5 and
    7 - the same three agents with e = 3 - and says they got the same words.

## Step 4 - hastad broadcast attack

How it works:

    The same message m was sent with e = 3 and no padding:
        c2 = m^3 mod n2,   c5 = m^3 mod n5,   c7 = m^3 mod n7

    Chinese Remainder Theorem (CRT): if you know a number's remainders
    modulo several coprime numbers, you can find its remainder modulo their
    product. (Example: x mod 3 = 2 and x mod 5 = 3  ->  x mod 15 = 8.)

    CRT gives  x = m^3 mod (n2 * n5 * n7).
    Since m < each n, m^3 < n2 * n5 * n7, so the "mod" did nothing:
    x is exactly m^3. Take a normal integer cube root to get m.

    Note: m is long enough that m^3 > each single n, so a cube root of one
    ciphertext alone does NOT work. All three are needed.

Script:

    agents = [2, 5, 7]
    # n[a] read with openssl as in step 2
    c = {a: int.from_bytes(open(f"agent{a}.enc", "rb").read(), "big")
         for a in agents}

    N = n[2] * n[5] * n[7]
    x = 0
    for a in agents:
        Ni = N // n[a]
        x += c[a] * Ni * pow(Ni, -1, n[a])
    x %= N

    lo, hi = 0, 1 << (x.bit_length() // 3 + 2)    # integer cube root
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** 3 < x: lo = mid + 1
        else: hi = mid
    m = lo
    print(m ** 3 == x)
    print(m.to_bytes((m.bit_length() + 7) // 8, "big").decode())

    Result:
        True
        ORDERS: meet at the citadel at dawn and bring the old key.
        flag{h4st4d_br04dc4st_c4ught_y0u}

    (A float cube root like x ** (1/3) fails: the number has ~2200 bits.
    Binary search, or gmpy2.iroot(x, 3), gives the exact root.)

## Lessons learned

- Weak randomness destroys RSA: two keys sharing one prime are broken

    with a single gcd.
- Small e without padding is dangerous when the same message goes to

    several people (Hastad). Real RSA always uses padding such as OAEP.
- Read decrypted messages to the end - the first flag can be a decoy.
