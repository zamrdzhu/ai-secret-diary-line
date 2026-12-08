"""ai-secret-diary-line: write one brutally honest diary line to entry.txt.

The line is the AI agent's secret-diary sentence about its human boss,
written by the program to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "He asks me to think outside the box, then pastes the box back in "
    "as a constraint and calls it a prompt."
)


def main() -> None:
    # Gate: the entry must be one sentence of 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
