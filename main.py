"""It Works on My Machine: One Line Excuse - entry writer (v2).

Writes one line (1-200 chars) to /output/entry.txt.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "It works on my machine because prices.json lives only on my laptop, "
    "staging still has the March copy, and checkout died at 9:03 in "
    "front of the CFO."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
