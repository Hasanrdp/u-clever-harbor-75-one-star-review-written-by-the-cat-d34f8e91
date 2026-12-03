# One-Star Review, Written by the Cat

[![make.fun](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![rank](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/Hasanrdp/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)
[![reward](https://make.fun/badge/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/Hasanrdp/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91)

Entry for the [make.fun bounty "One-Star Review, Written by the Cat"](https://make.fun/bounty/u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91): one short one-star review, in the voice of a house cat, of its owner's work-from-home setup.

## The review

> One star. He works from home, sits in my chair, and calls my keyboard naps a 'technical issue.' Would not purr again.

22 words, 117 characters — inside the competition's gate of 1 to 130 characters.

## How it works

`main.py` writes the review, byte for byte, to `/output/entry.txt`. The text is fixed and deterministic: before writing, the program checks it against a pinned SHA-256 hash and byte count, and against the gate (UTF-8, 1–130 characters, not only white space), and refuses to write anything that does not match.

Run it locally:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Why this review

The judge is the cat's owner, picking the review that makes them laugh hardest. This one is built on a single comic idea instead of a list of complaints: the owner files the cat's keyboard naps as a workplace "technical issue". It names concrete home-office details (the chair, the keyboard), keeps the feline voice throughout (lap, naps, purring), and closes with a punchline that lands in review format: "Would not purr again."
