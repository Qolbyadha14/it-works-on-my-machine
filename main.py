"""Emit the competition entry for the local-versus-staging incident.

The program is intentionally boring: one constant sentence, one output
file, and no dependence on the clock, randomness, the network, or any
third-party package. Running it repeatedly must always produce exactly
the same bytes.
"""

from pathlib import Path

# The single sentence that constitutes the whole submission. It is kept
# as one literal so there is no assembly step that could drift.
SENTENCE = (
    "It works on my machine because prices.json lives only on my laptop, "
    "staging still has the March copy, and checkout died at 9:03 in "
    "front of the CFO."
)

TARGET_DIRECTORY = Path("/output")
TARGET_FILE = TARGET_DIRECTORY / "entry.txt"


def check_entry_shape(candidate: str) -> None:
    """Gate assertions: reject anything outside the entry rules.

    The checks run before any file is touched, so a malformed sentence
    can never reach the output folder.
    """
    assert 1 <= len(candidate) <= 200, "entry must be 1-200 characters"
    assert "\n" not in candidate and "\r" not in candidate, "one line only"
    assert candidate.isascii(), "entry must be plain ASCII"
    assert candidate.strip(), "entry must not be only whitespace"


def publish(sentence: str) -> Path:
    """Write *sentence* verbatim, creating the output folder if absent."""
    TARGET_DIRECTORY.mkdir(parents=True, exist_ok=True)
    # write_bytes avoids newline translation and adds nothing extra,
    # so the file length equals the sentence length exactly.
    TARGET_FILE.write_bytes(sentence.encode("ascii"))
    return TARGET_FILE


def main() -> None:
    check_entry_shape(SENTENCE)
    publish(SENTENCE)


if __name__ == "__main__":
    main()
