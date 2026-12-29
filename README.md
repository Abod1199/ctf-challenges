# CTF Challenges

Capture the Flag challenges I designed, mostly cryptography. Each one comes with the original files, a write-up that explains why the attack works, and a solver script you can run.

| Challenge | Category | Difficulty | What it tests |
|---|---|---|---|
| [Color Codes](color-codes/) | Crypto | Easy | Reading pixel values as ASCII |
| [The Baker's Last Letter](bakers-last-letter/) | Crypto | Easy | Reversal, Base64 with a custom alphabet, Caesar |
| [The Silent Formula](the-silent-formula/) | Crypto / Misc | Easy | Base64, turning a story into arithmetic, encrypted ZIP |
| [Eggs](eggs/) | Crypto | Easy | Recognising and peeling nested encodings |
| [Can You Get It?](can-you-get-it/) | Steganography | Easy | File signatures, data hidden in a JPEG |
| [The Vault](the-vault/) | Crypto | Medium | Repeating-key XOR broken with known file headers, LSB |
| [Step by Step](step-by-step/) | Crypto | Medium-Hard | Glyph substitution, Beaufort, Base32, XOR, a decoy flag |
| [Eight Agents](eight-agents/) | Crypto / RSA | Medium-Hard | Shared primes (gcd) and Hastad's broadcast attack |
| [Weak Handshake](weak-handshake/) | Crypto / Network | Very Hard | Diffie-Hellman downgrade, smooth p-1, Pohlig-Hellman |
| [Moonlight](moonlight/) | Stego / Crypto | Very Hard | Metadata decoy, LSB extraction, AES key from scattered clues |
| [The Careless Signer](careless-signer/) | Crypto / ECDSA | Insane | Biased ECDSA nonces, Hidden Number Problem, BKZ lattice reduction |

Several challenges contain a decoy flag. Finding the first `flag{...}` is not always the end.

## How to use this repository

Each folder has the same layout:

- `README.md`: the challenge description. No spoilers.
- `challenge/`: the files a player receives.
- `solution/`: hints, write-up, solver, and for some challenges the generator I used to build the files. **These contain the flag.**

Flag format: `flag{...}`

## Running the solvers

Install the Python packages, then run any solver from anywhere:

```bash
pip install -r requirements.txt
python3 eight-agents/solution/solve.py
```

The Careless Signer needs `fpylll` (lattice reduction). Can You Get It? also needs [`steghide`](https://steghide.sourceforge.net/) on your PATH.

## Author

Abdalelah Abu Saleem · [TryHackMe](https://tryhackme.com/p/Abdalelah) · [LinkedIn](https://www.linkedin.com/in/abod-abusaleem)
