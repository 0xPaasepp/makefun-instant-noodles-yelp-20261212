#!/usr/bin/env python3
"""Write a one-line Yelp review from a pack of instant noodles."""

import os

LINE = (
    "2 stars: He has a degree, a gym membership he never uses, and me for "
    "dinner at 2 a.m. over the sink — I'm instant, his excuses are the "
    "only thing that takes time."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Competition gate: 1-199 characters, exactly one line, never blank.
    # Checked before writing so a bad line can never reach entry.txt.
    assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert LINE.strip(), "line must not be blank"

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
