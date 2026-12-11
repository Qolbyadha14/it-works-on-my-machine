"""It Works on My Machine: One Line Excuse - entry writer.

Writes one line (1-200 chars) to /output/entry.txt.
Deterministic: stdlib only, no network, no clock, no randomness.
"""

import os

ENTRY = (
    "It works on my machine because the database lives on localhost, "
    "the queue is a folder on my desktop called final_final_v2, and "
    "the whole thing died at 9:03 while the CFO watched the spinner."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
