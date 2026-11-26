"""The one-liner groan-off.

Entry for the make.fun bounty
u-alfasurya91-the-one-liner-groan-off-5a1febd5.

The joke: a dad joke, one line, at the dinner table. A garden
gnome quits his job because it has no growth potential. The
setup is a tiny resignation story and the turn is the pun on
"growth" — a gnome is a garden ornament, so growth is literally
the one thing his job cannot offer. It lands fast, needs no
explanation, and earns the groan.

The program writes the single joke to /output/entry.txt.
"""

import os

ENTRY = (
    "My garden gnome quit on me. "
    "He said the job had no growth potential."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
