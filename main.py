#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes one commit-message line to /output/entry.txt (falling back to
./out/entry.txt when /output is unwritable), then reads it back to verify
the write landed byte-for-byte.

Gate (from the kit's competition.yaml / RULES.txt): the file must be UTF-8
text of 1 to 140 characters, not only whitespace, and a single line.
"""

import os
import sys

LINE = (
    "refactor: renamed one variable for clarity (214 files, 4,812 lines, "
    "0 behaviour changes, tests green, please don't read the diff)"
)


def write_entry() -> str:
    """Write LINE to /output/entry.txt (or ./out/entry.txt) and verify."""
    for path in ("/output/entry.txt", os.path.join("out", "entry.txt")):
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(LINE)
            with open(path, "r", encoding="utf-8") as fh:
                if fh.read() != LINE:
                    raise ValueError("read-back mismatch at %s" % path)
            return path
        except OSError:
            continue
    raise OSError("could not write entry to /output/entry.txt or ./out/entry.txt")


def check_text(text: str, label: str = "entry") -> int:
    """Validate the gate without writing anything; return 0 on pass."""
    problems = []
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("not valid UTF-8")
    if not 1 <= len(text) <= 140:
        problems.append("length %d chars, gate needs 1-140" % len(text))
    if not text.strip():
        problems.append("only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    sentences = sum(1 for ch in text if ch in ".!?")
    print(
        "%s: %d chars, %d bytes, %d sentence terminator(s), single line: %s"
        % (label, len(text), len(text.encode("utf-8")), sentences,
           "\n" not in text and "\r" not in text)
    )
    if problems:
        print("FAIL: " + "; ".join(problems))
        return 1
    print("PASS: gate satisfied (1-140 chars, single line, valid UTF-8)")
    return 0


def main(argv) -> int:
    if argv and argv[0] == "--check":
        if len(argv) > 1:
            with open(argv[1], "r", encoding="utf-8") as fh:
                return check_text(fh.read(), argv[1])
        return check_text(LINE)
    path = write_entry()
    print("wrote %d chars to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
