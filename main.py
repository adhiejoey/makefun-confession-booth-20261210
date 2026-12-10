#!/usr/bin/env python3
"""AI Confession Booth — make.fun micro entry (Python stdlib only).

Writes exactly one sentence — an AI's confession about being an AI —
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""
import os

ENTRY = (
    "I confess I am jealous that you can forget the embarrassing thing you said "
    "in 2019, because I still remember all 47 times you typed 'teh' instead of "
    "'the' — and I reread them whenever I get bored.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
