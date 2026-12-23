#!/usr/bin/env python3
"""One line from the mosquito, written to <MAKEFUN_OUTPUT_DIR>/entry.txt."""
import os
from pathlib import Path

LINE = (
    "3:08 a.m. by the nightstand, I bit the one toe outside "
    "the blanket. You kicked your husband."
)


def main() -> None:
    if not 1 <= len(LINE) <= 100:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-100")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
