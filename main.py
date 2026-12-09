#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — writes one rule to /output/entry.txt.

The rule is baked in as a constant: the grader sandbox has no network.
Gate: entry.txt must be UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "When a fix works locally but fails in production, stop re-reading your code "
    "and diff the two environments first: one stale env var, cached build, or "
    "pinned version is usually the whole bug."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    if text.count(".") > 1 or "!" in text or "?" in text:
        print("entry must be a single sentence", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
