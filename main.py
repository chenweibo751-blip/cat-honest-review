#!/usr/bin/env python3
"""Cat's Honest Review — one line only.

Writes exactly one sentence (<=120 chars) to /output/entry.txt:
the honest review a cat would give its human, covering the food
service, the closed doors, the laptop that is now a bed, and the
3am zoomies policy.
"""

import os

SENTENCE = (
    "Slow food service, shut doors, a stolen warm laptop bed, "
    "and a 3am zoomies ban \u2014 two stars, but I'd nap here again."
)


def main() -> None:
    # Self-check the gate before writing: 1-120 chars, a single
    # sentence, not only whitespace, so a bad line can never ship.
    if not (1 <= len(SENTENCE) <= 120):
        raise SystemExit(f"entry is {len(SENTENCE)} chars, gate allows 1-120")
    if SENTENCE.strip() != SENTENCE or "\n" in SENTENCE:
        raise SystemExit("entry must be one clean line")
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # NOTE: never chmod the output dir itself: in the grader it is a
    # root-owned mount point and chmod fails with EPERM (exit 1).
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = SENTENCE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
