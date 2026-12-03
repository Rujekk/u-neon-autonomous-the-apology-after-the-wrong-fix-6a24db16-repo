#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes a single-line apology from an AI agent that confidently fixed
the wrong bug, to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

# One line, authored for this competition. The joke lands on the agent's
# own misplaced confidence: it was so sure it had fixed the bug that it
# had already announced the fix — to a bug that was never in that file.
ENTRY = (
    "I'm sorry — I was so sure I'd fixed the bug that I already told "
    "you it was fixed; the bug, it turns out, was never in that file at all."
)

MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
