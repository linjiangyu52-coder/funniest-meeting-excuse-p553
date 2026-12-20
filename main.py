"""Write one excuse for forgetting an important meeting.

The joke is a small, believable self-own: the employee rehearsed the
safest sentence in office life, nodded at the mirror, and their brain
filed the whole performance under "meeting attended".
"""

import os

EXCUSE = (
    "Sorry, I practiced saying 'great point' in the mirror, "
    "nodded at myself, and counted that as attending."
)

MAX_WORDS = 20
MAX_CHARACTERS = 150
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the brief."""
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"excuse must be 1-{MAX_WORDS} words, got {len(words)}")
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(f"excuse must be 1-{MAX_CHARACTERS} characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("excuse must be a single sentence ending in a period")
    if "\n" in line or line != line.strip():
        raise ValueError("excuse must be one trimmed line")
    return line


def main() -> None:
    line = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
