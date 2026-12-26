"""Alarm clock entry for make.fun.

Writes one line (what you mutter at the alarm, 160 characters or fewer)
to entry.txt in the output directory and prints it.
"""
import os
from pathlib import Path

LINE = (
    "Five more minutes and I'll become a person who makes the bed, "
    "answers emails, and never negotiates with a snooze button "
    "again—starting tomorrow."
)
MAX_CHARS = 160


def main() -> int:
    assert 1 <= len(LINE) <= MAX_CHARS
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
