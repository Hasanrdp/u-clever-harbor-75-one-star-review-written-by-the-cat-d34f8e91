#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Entry for make.fun competition
u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.

The program writes one short one-star review, in the voice of a house
cat, of its owner's work-from-home setup, to /output/entry.txt.

The review is fixed and deterministic: the same bytes are written on
every run. Before writing, the program checks the text against its
pinned SHA-256 and byte count, and against the competition gate
(UTF-8 text of 1 to 130 characters, not only white space), and refuses
to write anything that does not match. The output directory defaults
to /output, the path the grading sandbox mounts; OUTPUT_DIR overrides
it for a local trial only and changes nothing about the review.
"""

import hashlib
import os
import sys

REVIEW = (
    "One star. He works from home, sits in my chair, and calls my "
    "keyboard naps a 'technical issue.' Would not purr again."
)

# Pinned identity of the review text, verified before every write.
EXPECTED_SHA256 = "b8d7b7f745519adf7a985ca4f665189ebf6e3fcb88ed2d10bf6c1f31900d19f5"
EXPECTED_BYTES = 117
MAX_CHARS = 130


def main() -> int:
    text = REVIEW
    encoded = text.encode("utf-8")

    if len(encoded) != EXPECTED_BYTES:
        print(
            f"refusing to write: {len(encoded)} bytes, "
            f"expected {EXPECTED_BYTES}",
            file=sys.stderr,
        )
        return 1
    if hashlib.sha256(encoded).hexdigest() != EXPECTED_SHA256:
        print("refusing to write: sha256 mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        print("refusing to write: gate check failed", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    print(f"wrote {len(encoded)} bytes to {out_path}")
    print(f"sha256: {hashlib.sha256(encoded).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
