#!/usr/bin/env python3
"""Write this entry's one-line noodle review to the output directory.

The review itself lives in entry.txt next to this file, so the text has a
single home. This program reads it, checks it against the competition gate
(UTF-8, 1-199 characters, not only whitespace) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output.

Deterministic by construction: no clock, no randomness, no network. The
output is exactly the stripped source line, with no trailing newline, so
every run emits identical bytes.
"""

import os
import pathlib

MAX_CHARS = 199
HERE = pathlib.Path(__file__).resolve().parent


def review() -> str:
    """The one-line review, stripped of any editing whitespace."""
    return (HERE / "entry.txt").read_text(encoding="utf-8").strip()


def check(line: str) -> str:
    """Fail loudly rather than ship a line the gate would mark invalid."""
    if not line:
        raise ValueError("review is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} characters, limit {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("review must be a single line")
    return line


def main() -> None:
    line = check(review())
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_bytes(line.encode("utf-8"))
    print(f"wrote {len(line)} chars to {out_file}")


if __name__ == "__main__":
    main()
