#!/usr/bin/env python3
"""Prediction 2030: one wholesome future headline."""
import os
from pathlib import Path

# The fridge orders, judges, then doubts the cake.
LINE = "In 2030, my fridge will order the milk, judge the leftovers, and still ask if I am sure about the cake."
LIMIT = 160


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
