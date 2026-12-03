"""Ship the finished front page to the output path.

The drawing lives in make_front_page.py, which writes entry.png
beside this file. This program only moves those bytes to
/output/entry.txt's neighbour: it reads the PNG, checks the magic
bytes, writes the copy, and then reads the copy back and compares
it byte for byte with the source before it prints anything. Give
it a path as the first argument to write the copy somewhere else
for a local dry run.
"""

import hashlib
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DESTINATION = Path("/output/entry.png")
MAGIC = b"\x89PNG\r\n\x1a\n"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def place_copy(where):
    raw = SOURCE.read_bytes()
    if raw[:8] != MAGIC:
        raise SystemExit("entry.png is not a PNG; run make_front_page.py first")
    where.parent.mkdir(parents=True, exist_ok=True)
    where.write_bytes(raw)
    again = where.read_bytes()
    if len(again) != len(raw) or digest(again) != digest(raw):
        raise SystemExit("copy mismatch: the output differs from entry.png")
    print(f"wrote {where} ({len(raw)} bytes, sha256 {digest(raw)[:8]})")


if __name__ == "__main__":
    place_copy(Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINATION)
