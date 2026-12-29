# Write-up: The Silent Formula

## 1. Decode the story

`story.txt` is one long line of letters and digits, with `+`, `/` and a trailing `=`. That is Base64, which stores every 3 bytes as 4 printable characters and pads the end with `=`. It is an encoding, not encryption, so no key is needed.

```bash
base64 -d story.txt
```

## 2. Turn the clues into numbers

The closing note gives the order: the tower, the clocks, the growth of six, and the twins of the curve.

| Clue | Maths | Value |
|---|---|---|
| "a tower of twos, ten levels tall" | 2^10 | `1024` |
| "Seven clocks, thirteen gears, and five forgotten ones" | 7 × 13 + 5 | `96` |
| the numbers 1 to 6 linked with stars | 6! | `720` |
| "A thing squared, minus itself fivefold, yet it leaves six behind" | x² − 5x + 6 = 0, so x = 2 or 3 | `23` |

The last clue asks for both roots "together", so they are joined as `23` rather than added.

## 3. Open the archive

Joining the four values in order gives the ZIP password: `10249672023`.

```bash
unzip -P 10249672023 secret.zip
cat flag.txt
```

## Flag

`flag{Mathematics_Is_Life}`

## Note on the design

The archive uses the legacy ZipCrypto cipher, which is weak, and an 11-digit numeric password can be brute-forced with enough computing time. Solving the story is the intended route. A real archive should use AES-256 and a long passphrase.
