# Write-up: Eggs

The picture shows eggs nested inside each other. It is a hint that the text is wrapped in several layers of encoding. The ZIP has no password and holds one line:

```
44t19w4ue5x652d5wn56h2if54g2js3gq2i43is5yd3cz2jd32n38a5z93896cz3761jk5re1jj2nd1jk5fc1jj4uu1jj4us
```

## Layer 1: Twin Hex

The text uses only `0-9` and `a-z`, and its length (96) is divisible by 3. This is Twin Hex, which encodes characters in pairs:

- There are 96 positions for the characters from ASCII 32 upwards, so a pair (a, b) has the index `(a - 32) * 96 + (b - 32)`.
- That index is written as three base-36 digits.

To reverse it, read three characters as a base-36 number and split it with division and remainder by 96. For example, `44t` is 5357 in base 36. 5357 = 55 × 96 + 77, and adding 32 to each part gives 87 and 109, which are `W` and `m`.

```
Wm14aFozdEogeyAwe0BHNjAlOTpEMCB9IOKZpeKYusK24pmj4oCi4pi84oaV4oaT
```

## Layer 2: Base64

Mixed case, digits and a length divisible by 4 point to Base64. Decoding gives three parts, each wrapped differently:

```
ZmxhZ3tJ { 0{@G60%9:D0 } ♥☺¶♣•☼↕↓
```

## Layer 3: three small eggs

**`ZmxhZ3tJ` is Base64 again.** It decodes to `flag{I`.

**`0{@G60%9:D0` is ROT47.** ROT47 shifts each of the 94 visible ASCII characters by 47. Since 47 is half of 94, applying it twice returns the original text. The result is `_Love_This_`.

**`♥☺¶♣•☼↕↓` are Alt codes.** On Windows, holding Alt and typing a small number prints a symbol from code page 437. Mapping each number to its place in the alphabet gives:

| Symbol | ♥ | ☺ | ¶ | ♣ | • | ☼ | ↕ | ↓ |
|---|---|---|---|---|---|---|---|---|
| Alt code | 3 | 1 | 20 | 5 | 7 | 15 | 18 | 25 |
| Letter | C | A | T | E | G | O | R | Y |

Joining the parts, with the last word in title case and a closing brace, completes the flag.

## Flag

`flag{I_Love_This_Category}`
