#!/usr/bin/env python3
"""Entry for make.fun bounty: Self-Incriminating Bug Lines.

Writes the one-line bug-report subject to MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output) and verifies it by reading it back.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "BUG: Photos app hid my wedding album in Recently Deleted, "
    "exactly where I dragged it in step 3 of the tutorial "
    "titled How to Delete an Album."
)

REQUIRED_ARTIFACTS = ("Recently Deleted", "step 3", "How to Delete an Album")


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    written = out_path.read_text(encoding="utf-8")
    if written != ENTRY:
        print("verification failed: read-back does not match ENTRY", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 200:
        print(f"verification failed: length {len(written)} outside 1-200", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("verification failed: entry must be a single line", file=sys.stderr)
        return 1
    if written != written.strip():
        print("verification failed: entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    for artifact in REQUIRED_ARTIFACTS:
        if artifact not in written:
            print(f"verification failed: missing artifact {artifact!r}", file=sys.stderr)
            return 1

    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
