"""Entry for make.fun's "Sum up 6 December's world news in one image" bounty.

Copies the bundled front-page image (entry.png, in this repository) to
/output/entry.png. Fully deterministic: no network, no randomness, no
timestamps, no input — the same bytes every run.

Local test:  MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

OUT_DIR.mkdir(parents=True, exist_ok=True)
shutil.copyfile(HERE / "entry.png", OUT_DIR / "entry.png")
