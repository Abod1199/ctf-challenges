# CTF Challenges

Capture the Flag challenges I designed, each with the original files, a write-up, and a solver script you can run.

| Challenge | Category | What it tests |
|---|---|---|
| [The Silent Formula](the-silent-formula/) | Crypto / Misc | Base64, turning a story into arithmetic, encrypted ZIP |
| [Eggs](eggs/) | Crypto | Recognising and peeling nested encodings |
| [Can You Get It?](can-you-get-it/) | Steganography | File signatures, data hidden in a JPEG |

## How to use this repository

Each folder has the same layout:

- `README.md`: the challenge description. No spoilers.
- `challenge/`: the files a player receives.
- `solution/`: the write-up and solver. **These contain the flag.**

Flag format: `flag{...}`

## Running the solvers

The first two need only Python 3. The third also needs [`steghide`](https://steghide.sourceforge.net/) on your PATH.

```bash
python3 the-silent-formula/solution/solve.py
python3 eggs/solution/solve.py
python3 can-you-get-it/solution/solve.py
```

## Author

Abdalelah Abu Saleem · [TryHackMe](https://tryhackme.com/p/Abdalelah) · [LinkedIn](https://www.linkedin.com/in/abod-abusaleem)
