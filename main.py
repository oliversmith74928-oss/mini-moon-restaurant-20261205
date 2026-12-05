#!/usr/bin/env python3
"""Write entry.txt: a one-sentence restaurant review of the Moon.

Reads nothing, uses only the Python standard library, and writes
only to MAKEFUN_OUTPUT_DIR. Deterministic: the same sentence every run.

Revision: trimmed the first draft from 283 to 233 characters so the
entry fits the 240-character gate while keeping verdict, complaint,
recommendation, atmosphere and bill in a single sentence.
"""
import os

SENTENCE = (
    "The Moon's restaurant seats twelve by a crater, serves grey dust on a "
    "footprint-sized plate, charges three days of travel, and still earns one "
    "star for a view no earthly room can touch \u2014 go once for the silence, "
    "and never book again."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    text = SENTENCE
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"
    assert text.strip() and text.count(".") == 1 and text.endswith("."), \
        "must be exactly one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
