#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- the apology a housecat gives after knocking
a full cup of coffee onto a keyboard, with no genuine regret anywhere in
it -- to /output/entry.txt.

Deterministic (two runs write byte-identical output), standard library only,
no network.
"""

import os
import sys

LINE = (
    "I knocked your coffee onto the keyboard because the cup was in my "
    "sunspot; the keyboard took it like a champ, and I regret nothing."
)

# The gate allows 1 to 200 characters of UTF-8 text, not only white space.
MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise SystemExit("entry line fails the 1-200 character gate")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
