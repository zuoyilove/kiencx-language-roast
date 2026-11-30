"""One-Line Language Roast entry.

Writes one roast line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the line is fixed in this file; no clock, no randomness,
no network, no third-party imports (standard library only).

Revision: the line is validated against the competition gate before it
is written, so an out-of-gate edit fails loudly here instead of
silently shipping an invalid entry.
"""

import os

LINE = "JavaScript has both null and undefined, because one way to represent nothing simply wasn't confusing enough."

MAX_CHARS = 160


def validate_line(line: str) -> str:
    """Check the roast against the gate: 1-160 chars, non-blank, one line."""
    if not line.strip():
        raise ValueError("roast line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"roast line is {len(line)} chars, over the {MAX_CHARS}-char limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    return line


def main() -> None:
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
