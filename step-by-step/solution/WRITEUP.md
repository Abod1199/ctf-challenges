# Step by Step: write-up

- **Category:** Crypto
- **Difficulty:** Medium-Hard
- **Flag:** `flag{gl1phs_4nd_l13s_c4nt_st0p_m3}`
- **Decoy:** `flag{n1c3_try_but_y0ur_41_l13d_t0_y0u}` (NOT the flag)

## Overview

    stage1.png  --(substitution with invented glyphs)-->  KEY = PETRAROSE
    stage2.txt  --(Beaufort, key PETRAROSE)----------->  Base32 text
    Base32      --(decode)---------------------------->  Hex string
    Hex bytes   = [decoy XOR 0x5A] + [real flag XOR "PETRAROSE"]

The trap: a single-byte XOR brute force finds a flag-looking string first.
It is a decoy. The real flag is in the bytes after it, XORed with the key
from lock 1.

## LOCK 1 - THE WATCHMAN'S SIGNS (stage1.png)

How it works:

    Every sign stands for one English letter, always the same one. This is
    a monoalphabetic substitution cipher - the shapes hide what each letter
    looks like, but NOT the patterns of the language: word lengths, repeated
    letters, and how often each letter appears.

Step 1 - Transcribe the signs.

    Give the first sign the label "a", the next new sign "b", and so on.
    When a sign repeats, reuse its label. Keep the gaps between words.

        abcd ebc efad ghccig ebc
        fhj akelbmkd akhng khfdo
        ebc akhh kdj lfpdeg ebc
        gekqg krfsc ebc okec bc
        dcscq gickng ef kdtfdc
        rpe bc hckscg gmkhh guodg
        vfq ebfgc abf ndfa bfa ef
        qckj ebcm uv tfp lkd qckj
        ebug ebcd ebc nct ug
        iceqkqfgc

Step 2 - Solve the substitution.

    Paste the text into quipqiup.com and press Solve. It matches word
    patterns against a dictionary. For example "ebc" appears many times
    and has 3 different letters -> most likely THE. "ghccig" has the
    pattern 1-2-3-3-4-1 -> SLEEPS.

    Result:
        WHEN THE TOWN SLEEPS THE OLD WATCHMAN WALKS ALONG THE WALL AND
        COUNTS THE STARS ABOVE THE GATE HE NEVER SPEAKS TO ANYONE BUT HE
        LEAVES SMALL SIGNS FOR THOSE WHO KNOW HOW TO READ THEM IF YOU CAN
        READ THIS THEN THE KEY IS PETRAROSE

    KEY = PETRAROSE

## LOCK 2 - THE ADMIRAL'S WAY (stage2.txt)

How it works:

    "Not the Frenchman's way" = not Vigenere (C = P + K).
    "The admiral's" = Sir Francis Beaufort, who created the Beaufort wind
    scale. The Beaufort cipher uses:

        C = (K - P) mod 26        and to decrypt:   P = (K - C) mod 26

    It is the same operation both ways (reciprocal). Using Vigenere with the
    right key gives garbage, because the sign of P is flipped.
    Only letters are changed; digits and "=" stay as they are, and the key
    only moves forward on letters.

Steps:

    dcode.fr -> Beaufort Cipher -> paste stage2.txt -> key PETRAROSE
    Set the output format to keep case and punctuation
    (French page: "Format du texte clair" = "Conserve (casse et ponctuation)"),
    otherwise dcode removes the digits and breaks the next step.

    Result (Base32):
        GNRTGNRTMIZWIMRRGM2DMYRTHE3DSMBVGJSTEOBSGMYDKMZYGJTDEZJQGUZDGNTB
        GJTDEOBQGU3GKNTCGA2TGNRWMI3DSM3FGA2TEZJWMEYDKMRTGZQTEZRSG4ZTMMRZ
        GM2TGNJTMEZTKMRTGYZDGNJTHAZTMMDCGY3DEZRTGYYTAM3GG42DMMZTGYYGEMZR
        G42TGYZTMIYGGMZWGI2DONJSGQYGIMTDGYYTGMQ=
        (one line in the real output)

## Lock 3 - 32 symbols

How it works:

    Base32 uses only A-Z and 2-7 (32 symbols). Each symbol carries 5 bits
    (2^5 = 32), so every 5 bytes become 8 symbols, padded with "=".

    CyberChef -> From Base32. Result is a hex string (0-9, a-f only), where
    every two characters are one byte:

        3c363b3d21346b3969052e282305382f2e05236a2f28056e6b05366b693e052e6a
        05236a2f27362935353a3523623538360b662f36103f7463360b31753c3b0c3624
        75240d2c6132

## Lock 4 - the single byte... and the trap

How XOR works:

    XOR compares bits: same -> 0, different -> 1.
    (message XOR key) XOR key = message, so the same operation encrypts and
    decrypts. With a 1-byte key there are only 256 possibilities.

Step 1 - Brute force a single byte.

    CyberChef: From Hex -> XOR Brute Force (crib: flag{)

        Key = 5a: flag{n1c3_try_but_y0ur_41_l13d_t0_y0u}lsoo`oy8oblQ<ulJe...

    The flag literally tells you it is a trap - and the bytes after the "}"
    are still garbage. Something is still encrypted.

Step 2 - Use what you already own.

    PETRAROSE was used only once so far. The remaining bytes are XORed with
    a repeating key: byte 1 with 'P', byte 2 with 'E', ... byte 10 with 'P'
    again (like Vigenere, but on bytes).

    The decoy is 38 characters = 38 bytes, so drop the first 38 bytes:

    CyberChef recipe:
        From Hex
        Drop bytes   (Start: 0, Length: 38)
        XOR          (Key: PETRAROSE, type UTF8)

    Result: flag{gl1phs_4nd_l13s_c4nt_st0p_m3}

    Starting even one byte too early or too late breaks everything: every
    byte would be XORed with the wrong letter of the key.

## SOLVER SCRIPT (Python, locks 2-4)

    import base64
    KEY = "PETRAROSE"                         # from lock 1

    c = open("stage2.txt").read().strip()
    out, i = "", 0
    for ch in c:                              # lock 2: Beaufort P = K - C
        if ch.isalpha():
            out += chr((ord(KEY[i % len(KEY)]) - ord(ch)) % 26 + 65); i += 1
        else:
            out += ch
    data = bytes.fromhex(base64.b32decode(out).decode())   # lock 3

    print(bytes(b ^ 0x5A for b in data[:38]))              # decoy
    rest = data[38:]
    print(bytes(b ^ ord(KEY[i % len(KEY)]) for i, b in enumerate(rest)))

## Lessons learned

- Substitution ciphers hide shapes, not patterns. Word patterns and letter

    frequencies break them, whatever symbols are used.
- Beaufort looks like Vigenere but subtracts instead of adds; the same

    function encrypts and decrypts.
- Base32 and hex are encodings, not encryption.
- The first flag-looking string is not always the answer. Check whether

    every piece of information was used, and whether any bytes are left
    unexplained.
