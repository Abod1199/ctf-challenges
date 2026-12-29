# The Baker's Last Letter: write-up

- **Category:** Crypto
- **Difficulty:** Easy
- **Flag:** `flag{r34d_th3_st0ry_b4ckw4rds}`

## The idea

The flag went through three layers. Each of Grandpa's habits in the story
describes one layer:

    Habit in the story                              Layer
    ----------------------------------------------  ------------------------
    One loaf for each of 7 grandchildren,           Caesar shift +7
      "moves my love one step further"
    "Sixty-four folds", counted from the bottom     Base64 with a CUSTOM
      shelf up (0-9, then a-z, then A-Z, + /)         alphabet
    Reads letters from the last one to the first    String reversed

Encryption order was:

    flag -> Caesar +7 -> Base64 (custom alphabet) -> Reverse

So decryption goes in the opposite order:

    Reverse -> Base64 decode (custom alphabet) -> Caesar -7

The ciphertext is not in the text file at all: it is handwritten on
note.png, so it must be copied by hand.

## How each layer works

Reverse:

    Write the string backwards. "abc" -> "cba".

Base64 and custom alphabets:

    Base64 turns every 3 bytes (24 bits) into 4 groups of 6 bits.
    Each 6-bit group is a number from 0 to 63, and that number is used as
    an index into a 64-character alphabet.

    The standard alphabet is:
        ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/
        (index 0 = 'A', index 26 = 'a', index 52 = '0', 62 = '+', 63 = '/')

    Nothing forces us to use that order. Grandpa's shelves give:
        0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+/
        (index 0 = '0', index 10 = 'a', index 36 = 'A')

    Same algorithm, different lookup table. If you decode with the
    standard alphabet, every 6-bit value is wrong and you get garbage
    bytes - that is the sign the alphabet was changed.

Caesar:

    Every letter is shifted by a fixed amount. With shift 7: f->m, l->s.
    Digits and symbols stay the same. Decrypt by shifting back 7
    (= forward 19, because 26 - 7 = 19).

## Solving it

Step 1 - Transcribe the note (note.png)

    ZFTqVh3pOF6dFZBpV1joWZRcL5SnHhPcVJDrEdnr

    Be careful with letters that look alike in handwriting:
    p/P, o/O, c/C, s/S, v/V, w/W, z/Z. A single wrong character only
    corrupts 3 bytes of the output, so if one small part of the result is
    broken, fix the matching characters and try again.

Step 2 - Reverse it ("read it the way I read")

    rndErDJVcPhHnS5LcRZWoj1VpBZFd6FOp3hVqTFZ

Step 3 - Base64 decode with Grandpa's alphabet ("unfold it the way I

         taught you")
    Alphabet: 0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+/
    Result:   mshn{y34k_ao3_za0yf_i4jrd4ykz}

    This already looks like the flag format, but shifted:
    "mshn" vs "flag": m-f = 7, s-l = 7.

Step 4 - Caesar back by 7 ("walk back the steps I gave to each of my

         grandchildren": Lina, Omar, Yazan, Sara, Hadi, Rami, Noor = 7)
    flag{r34d_th3_st0ry_b4ckw4rds}

## Cyberchef recipe

    Reverse (by Character)
    From Base64   Alphabet: 0-9a-zA-Z+/
                  (or paste the full 64-character alphabet)
    ROT13         Amount: 19

## SOLVER SCRIPT (Python)

    import base64
    STD   = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
    ALPHA = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+/"

    c = "ZFTqVh3pOF6dFZBpV1joWZRcL5SnHhPcVJDrEdnr"
    s = c[::-1]                                         # reverse
    s = s.translate(str.maketrans(ALPHA, STD))          # map to std alphabet
    s = base64.b64decode(s).decode()                    # base64 decode
    print("".join(chr((ord(ch) - 97 - 7) % 26 + 97) if ch.islower() else ch
                  for ch in s))                         # caesar -7

## Lessons learned

- Layered encodings must be undone in reverse order.
- Base64 is only a lookup table: change the table and every standard

    decoder fails. If "Base64-looking" text decodes to garbage, suspect a
    custom alphabet.
- Knowing the flag format lets you spot a Caesar shift instantly.
- Read the whole story: every "strange habit" was a piece of the key.
