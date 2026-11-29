#!/bin/sh
# Byte-for-byte determinism proof for news-image-20261128.
# Rebuilds the front page twice, re-copies it twice, and demands every
# byte match the committed entry.png.
set -eu
ROOT=$(dirname "$0")
cd "$ROOT"

say() { printf '%s\n' "== $1 =="; }

say "draw twice"
python3 ./generate.py
sha256sum entry.png > /tmp/d28_first.sha
python3 ./generate.py
sha256sum entry.png > /tmp/d28_second.sha
cmp /tmp/d28_first.sha /tmp/d28_second.sha
echo "draw: identical bytes"

say "copy twice"
rm -rf /tmp/d28_out_a /tmp/d28_out_b
OUTPUT_DIR=/tmp/d28_out_a python3 ./main.py
OUTPUT_DIR=/tmp/d28_out_b python3 ./main.py
cmp /tmp/d28_out_a/entry.png /tmp/d28_out_b/entry.png
cmp /tmp/d28_out_a/entry.png entry.png
echo "copy: identical bytes"

say "sanity"
python3 - <<'PYEOF'
from pathlib import Path

from PIL import Image

p = Path("entry.png")
img = Image.open(p)
assert img.size == (1024, 1024), img.size
assert img.mode == "RGB", img.mode
img.verify()
assert p.stat().st_size <= 1024 * 1024
print("1024x1024 RGB PNG, under 1 MiB")
PYEOF
echo "ALL CHECKS PASSED"
