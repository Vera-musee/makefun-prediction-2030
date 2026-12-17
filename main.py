#!/usr/bin/env python3
"""prediction-2030 — one-line entry."""
import os
from pathlib import Path
# Fridge as life coach: ordering, judging, then doubting the cake lands the sting.
LINE = 'In 2030, my fridge will order the milk, judge the leftovers, and still ask if I am sure about the cake.'
assert 0 < len(LINE) <= 160 and "\n" not in LINE
assert LINE == LINE.strip()
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
