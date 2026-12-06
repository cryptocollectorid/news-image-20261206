"""Entry for make.fun's "Sum up 6 December's world news in one image" bounty.

Copies the bundled front-page image (entry.png, in this repository) to
/output/entry.png. Fully deterministic: no network, no randomness, no
timestamps, no input — the same bytes every run.

Local test:  MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 * 1024 * 1024  # 1 MiB entry limit

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT_DIR.mkdir(parents=True, exist_ok=True)
dest = OUT_DIR / "entry.png"
shutil.copyfile(HERE / "entry.png", dest)

# Verify the output before declaring success: it must exist, be a real
# PNG (8-byte signature), and fit within the 1 MiB entry limit. Fail
# loudly (non-zero exit) instead of silently shipping a bad file.
data = dest.read_bytes()
if len(data) == 0:
    print("error: output entry.png is empty", file=sys.stderr)
    raise SystemExit(1)
if data[:8] != PNG_SIGNATURE:
    print("error: output entry.png lacks the PNG signature", file=sys.stderr)
    raise SystemExit(1)
if len(data) > MAX_BYTES:
    print(
        f"error: output entry.png is {len(data)} bytes, over the 1 MiB limit",
        file=sys.stderr,
    )
    raise SystemExit(1)
