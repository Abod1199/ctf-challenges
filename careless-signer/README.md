# The Careless Signer

**Category:** Crypto / ECDSA · **Difficulty:** Insane

We pulled 90 signed "orders" off a compromised vault controller, together with the controller's public key and one AES-encrypted master message.

Every signature is valid under the public key. ECDSA on secp256k1 is not broken, and you are not asked to break it.

But the engineer who built this controller was in a hurry, and its random number generator was cheap. Cheap hardware rarely produces numbers that fill the whole range it should.

Recover the master message.

`signatures.json` contains:

- `curve`: secp256k1
- `Q_x`, `Q_y`: the controller public key
- `signatures`: 90 entries, each `{ msg, h, r, s }`, where `h = SHA-256(msg)` reduced mod n
- `aes`: AES-256-CBC with `key = SHA-256(private key d as 32 big-endian bytes)`, plus `iv` and `ct`

**Files:** [`signatures.json`](challenge/signatures.json)

Flag format: `flag{...}`

Stuck? Try the [hints](solution/HINTS.md) one at a time. Finished? Read the [write-up](solution/WRITEUP.md) ([Arabic](solution/WRITEUP_ar.txt)). Both contain spoilers.
