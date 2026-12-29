# Weak Handshake

**Category:** Crypto / Network · **Difficulty:** Very Hard

We tapped VaultCorp's network for a few seconds and caught Alice talking to the vault server. She sent Bob something important, but it was encrypted with a fresh Diffie-Hellman key.

...so it should be safe. Right?

From leaked firmware notes, the VCP/2 protocol works like this:

1. Agree on a group: `GROUP p=<hex> g=<hex>`
2. Exchange publics: `PUB A=<hex>` / `PUB B=<hex>`
3. `shared = B^a mod p` ( = `A^b mod p`)
4. `key = SHA-256(shared as big-endian bytes, same byte length as p)`
5. Message: `DATA iv=<hex> ct=<hex>` (AES-256-CBC, PKCS#7)

**Files:** [`capture.pcap`](challenge/capture.pcap)

Flag format: `flag{...}`

Stuck? Try the [hints](solution/HINTS.md) one at a time. Finished? Read the [write-up](solution/WRITEUP.md) ([Arabic](solution/WRITEUP_ar.txt)). Both contain spoilers.
