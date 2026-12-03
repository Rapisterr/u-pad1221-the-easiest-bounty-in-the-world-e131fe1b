"""Write the chosen word to /output/entry.txt — exactly one word, nothing else.

The word is "moonbruise": a bruised moon, beautiful and hurt at once.
It lands in one breath, needs no explanation, and is a fresh coinage
no other entrant is likely to have reached for.
"""

import os

WORD = "moonbruise"


def main() -> None:
    # Guard the gate: the entry must be exactly one word, never blank,
    # never more than one word, never only whitespace.
    if not WORD or any(c.isspace() for c in WORD):
        raise ValueError("entry must be exactly one word")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
