# Weak Handshake: write-up

- **Category:** Crypto
- **Difficulty:** Very Hard
- **Flag:** `flag{d0wngr4d3_t0_sm00th_dh_br0k3n}`
- **Decoy:** `flag{wrong_door_decrypt_the_real_message}` (HTTP, not the flag)

## Overview

A packet capture of Alice talking to a vault server over a custom protocol
(VCP/2) that does a Diffie-Hellman key exchange, then sends an AES message.
The flag is the decrypted message. Two things to notice:

    1. A DOWNGRADE: the strong 2048-bit group is rejected; a weak "LEGACY"
     group is used instead.
    2. The weak group's p-1 is SMOOTH, so the discrete log is easy
     (Pohlig-Hellman).

## Step 1 - find the right conversation

    tshark -r capture.pcap -q -z conv,tcp

Three TCP streams: one HTTP (contains the decoy flag in /notes.txt - ignore
it), and TWO on port 7443. Follow both:

    tshark -r capture.pcap -q -z follow,tcp,ascii,1
    tshark -r capture.pcap -q -z follow,tcp,ascii,2

Stream A: strong group (2048-bit p), server replies ERR 409, no DATA.
Stream B: LEGACY group (~514-bit p, g=5), carries PUB A, PUB B, and DATA.

## Step 2 - the downgrade

The server forced Alice from a safe 2048-bit MODP group down to a small
514-bit "legacy" group. Only Stream B carries the encrypted message, so use
its p, g, A, B, iv, ct.

## STEP 3 - SMOOTH p-1 (Pohlig-Hellman)

DH strength depends on the size of the largest prime factor of p-1, not on
the size of p. Factor p-1:

    from sympy import factorint
    factorint(p-1)

Every factor is tiny (~22 bits). A smooth p-1 means the discrete log splits
into one small DLP per prime factor, each solved fast, then recombined with
CRT. sympy does this automatically:

    from sympy.ntheory import discrete_log
    a = discrete_log(p, A, g)       # a few seconds

## Step 4 - derive key and decrypt

    shared = pow(B, a, p)
    length = (p.bit_length()+7)//8          # 65 bytes for a 514-bit p
    key = sha256(shared.to_bytes(length,"big")).digest()
    plaintext = AES-256-CBC(key, iv).decrypt(ct); strip PKCS#7

Result:

    Bob - the vault master key is: flag{d0wngr4d3_t0_sm00th_dh_br0k3n} ...

## Lessons learned

- Downgrade attacks are real (Logjam, 2015): forcing weak DH parameters.
- A 514-bit prime can look big yet be trivially weak if p-1 is smooth.

    Safe DH uses a "safe prime" where p-1 = 2q with q also prime.
- The key never crosses the wire in DH; Wireshark alone cannot reveal it.
