# The Careless Signer: write-up

- **Category:** Crypto / ECDSA + Lattice
- **Difficulty:** Insane
- **Flag:** `flag{l4tt1c3_hnp_b1as3d_n0nc3_k1ng}`

## Overview

90 valid ECDSA signatures (secp256k1), the signer's public key Q, and an
AES-256 message whose key is SHA-256(private key d). ECDSA is NOT broken.
The flaw: every nonce k is biased - only the low ~250 bits are used (top 6
bits are zero). Biased nonces turn signatures into a Hidden Number Problem
(HNP) solvable by lattice reduction.

## The math

ECDSA: s = k^-1 (h + r d) mod n  ->  k = s^-1 h + s^-1 r d (mod n).
Let b_i = s_i^-1 h_i, a_i = s_i^-1 r_i, so k_i = b_i + a_i d (mod n), with
k_i < 2^(256-L), L = 6. Eliminate d using signature 0:

    c_i = a_i * a_0^-1 mod n
    w_i = b_i - c_i b_0 mod n
    =>  k_i = c_i k_0 + w_i (mod n)

All k_i are small, so (k_0,...,k_{m-1}) is a short vector in a lattice.

## LATTICE (Kannan embedding, dimension m+1)

    B[0,0]=1 ;  B[0,i]=c_i (i>=1)
    B[i,i]=n  (i=1..m-1)
    B[m,i]=w_i (i>=1) ; B[m,m]=K   where K=2^(256-L)

Reduce. A row with last entry +-K has first entry +-k_0; then

    d = (k_0 - b_0) * a_0^-1 mod n ,  verify d*G == Q.

## Why it is insane

- The bias (6 bits) is NOT stated; you must discover it.
- With only 6 bits leaked you need ~90 signatures and a correct embedding.
- Plain LLL FAILS here; BKZ (block >= ~20) is required.

## Finish

    key = sha256(d.to_bytes(32,"big")).digest()
    plaintext = AES-256-CBC(key, iv).decrypt(ct)  -> flag

## Lessons learned

- Nonce quality is everything in ECDSA. A few biased bits across enough

    signatures leaks the private key (see Minerva, LadderLeak, PS3 hack).
- Lattice reduction (LLL/BKZ) is the core tool for the Hidden Number Problem.
