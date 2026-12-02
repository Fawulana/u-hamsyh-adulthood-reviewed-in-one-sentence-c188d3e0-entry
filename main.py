#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt. Deterministic, offline, standard library only.
"""

import os

SENTENCE = (
    "One star. Adulthood promised freedom, delivered bills, laundry, "
    "and a Sunday-night dread subscription with no cancel button."
)


def main() -> None:
    words = SENTENCE.split()
    assert len(words) <= 25, f"sentence is {len(words)} words, over the 25-word cap"
    assert "\n" not in SENTENCE and "http" not in SENTENCE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
