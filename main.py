"""One Line: The Moon's Review of Earth.

Writes a single line (at most 140 characters) in the voice of the Moon,
reviewing Earth after four billion years of watching it, to
/output/entry.txt. The file holds the line alone, with no trailing
newline, so the gate measures exactly the characters of the review.
"""

import os

# The Moon's review, in its own voice:
# - concrete: the tides it has pulled for four billion years;
# - a sting: that long service repaid by a species that stares back
#   through telescopes and calls it romance;
# - quotable: one sentence, no poetry, no filler.
LINE = (
    "Four billion years pulling your tides, and the best you could do "
    "was stare back through telescopes and call it romance."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line is {len(text)} chars, must be 1-140")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
