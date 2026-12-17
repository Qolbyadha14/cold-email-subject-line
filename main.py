"""The Cold-Email Subject Line Formula — make.fun entry.

One reusable fill-in subject-line formula plus one filled example,
under 40 words total and within the 280-character gate.
Deterministic, pure stdlib: no network, randomness, clock, or
model calls.
"""

import os

ENTRY = (
    "Formula: [Spotted leak + number] at [company]: [peer] cut it "
    "to [number] in [time] — want the fix?\n"
    "Example: Mobile checkout drops 38% at Brightcart: Cartly cut "
    "it to 11% in 9 days — want the fix?"
)


def main() -> None:
    # Gate: 1-280 UTF-8 characters. Task cap: under 40 words for
    # formula + example combined (labels included in the count).
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
