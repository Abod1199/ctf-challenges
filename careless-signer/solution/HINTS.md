# The Careless Signer: hints

Open one hint at a time.

<details><summary>Hint 1</summary>

Every signature is valid - ECDSA is not broken. The weakness is in HOW the nonces were generated. Re-read: "its random number generator was cheap. Cheap hardware rarely fills the whole range."

</details>

<details><summary>Hint 2</summary>

For each signature, k = s^-1 (h + r*d) mod n. If the nonces k are much smaller than n (top bits zero), each signature leaks a linear relation in the unknown private key d. This is the Hidden Number Problem.

</details>

<details><summary>Hint 3</summary>

Eliminate d between signatures and build a lattice whose short vector holds the small nonces (Kannan embedding). You will need MANY signatures because only ~6 bits are biased.

</details>

<details><summary>Hint 4</summary>

Plain LLL is NOT enough at this bias level - use BKZ (block size ~20+) with fpylll or SageMath. Recover d, verify d*G == Q, then AES key = SHA-256(d as 32 big-endian bytes); decrypt to get the flag.

</details>
