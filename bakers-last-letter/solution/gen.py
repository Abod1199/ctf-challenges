import base64
FLAG = "flag{r34d_th3_st0ry_b4ckw4rds}"
SHIFT = 7
STD = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
def keyed(k):
    out = ""
    for c in k + STD:
        if c not in out: out += c
    return out
ALPHA = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ+/"  # digits, lower, upper, symbols

def caesar(s, k):
    return "".join(chr((ord(c)-97+k)%26+97) if c.islower() else c for c in s)

s1 = caesar(FLAG, SHIFT)
s2 = base64.b64encode(s1.encode()).decode().translate(str.maketrans(STD, ALPHA))
s3 = s2[::-1]
if __name__ == "__main__":
    print("alphabet:", ALPHA)
    print(s1); print(s2); print("CIPHER:", s3)
    # what a solver gets with the STANDARD alphabet:
    try: print("std decode ->", base64.b64decode(s3[::-1]))
    except Exception as e: print("std decode error", e)
