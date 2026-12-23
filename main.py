#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse — one-line entry.

The whole entry is the single sentence below; running main.py writes
it to /output/entry.txt for the grader.
"""
import os

LINE = 'At 1%, this is my final message: tell my charger I loved it, and the group chat I saw everything.'

assert 0 < len(LINE) <= 150, "keep it to one short line"
assert len(LINE.split()) <= 20, "the final message must stay within 20 words"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
