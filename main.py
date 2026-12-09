#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes a single debugging rule (one sentence, under 200 characters)
to /output/entry.txt. Run with an optional output path for local checks:

    python3 main.py [output_path]
"""
import os
import sys

RULE = "When a function returns success but nothing changed, stop trusting the return code and verify the side effect itself before you touch anything else."


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(RULE)


if __name__ == "__main__":
    main()
