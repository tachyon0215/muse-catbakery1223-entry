"""A Cat Secretly Running a Christmas Bakery.

Writes the bundled 1024x1024 picture to the output directory as
entry.png (JPEG bytes, within the 1 MiB gate). Standard library only.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(here, "entry.png"), "rb") as f:
        payload = f.read()
    assert payload[:3] == b"\xff\xd8\xff", "entry image is not a JPEG"
    assert len(payload) <= 1_048_576, "entry image exceeds 1 MiB"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(payload)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({len(payload)} bytes)")


if __name__ == "__main__":
    main()
