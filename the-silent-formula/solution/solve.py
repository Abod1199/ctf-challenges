"""Solver for The Silent Formula."""
import base64
import math
import zipfile
from pathlib import Path

FILES = Path(__file__).resolve().parent.parent / "challenge"

story = base64.b64decode((FILES / "story.txt").read_text()).decode("ascii", "replace")
print(story.splitlines()[0])

tower = 2 ** 10
clocks = 7 * 13 + 5
growth = math.factorial(6)
twins = "".join(str(x) for x in range(10) if x * x - 5 * x + 6 == 0)

password = f"{tower}{clocks}{growth}{twins}"
print("Password:", password)

with zipfile.ZipFile(FILES / "secret.zip") as archive:
    print(archive.read("flag.txt", pwd=password.encode()).decode().strip())
