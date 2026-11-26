#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun entry (program/v1, pure stdlib).

Writes one funny single-line diagnosis from an AI therapist to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "Diagnosis: acute people-pleasing, complicated by chronic 'I'm fine.' "
    "Prognosis: good \u2014 once you stop apologizing to automated emails."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} out of range 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
