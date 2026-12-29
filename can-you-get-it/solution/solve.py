"""Solver for Can You Get It? Requires steghide on the PATH."""
import subprocess
import tempfile
from pathlib import Path

IMAGE = Path(__file__).resolve().parent.parent / "challenge" / "panda.png"

if IMAGE.read_bytes()[:3] == b"\xff\xd8\xff":
    print("The file is really a JPEG")

with tempfile.TemporaryDirectory() as folder:
    output = Path(folder) / "secret.txt"
    subprocess.run(
        ["steghide", "extract", "-sf", str(IMAGE), "-p", "", "-xf", str(output), "-q"],
        check=True,
    )
    print(output.read_text().strip())
