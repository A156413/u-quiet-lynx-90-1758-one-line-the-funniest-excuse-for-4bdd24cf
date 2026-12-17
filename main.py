#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single-line excuse to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable). The gate accepts
UTF-8 text of 1 to 140 characters; --check validates the line
against those constraints without writing anything.
"""

import os
import sys

# The excuse: a mundane GPS mishap escalates into parade etiquette.
# Ridiculous, yet just believable enough to say to a manager with a
# straight face -- and tight enough to land in one breath.
ENTRY = (
    "Sorry I'm late \u2014 my GPS sent me through a parade, "
    "and once you're in a parade, leaving feels rude."
)

MAX_CHARS = 140


def validate(text):
    """Return a list of constraint violations (empty when valid)."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")
    return problems


def output_path():
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.txt")
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main(argv):
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    if "--check" in argv:
        print(f"ok: {len(ENTRY)} chars, {len(ENTRY.split())} words, single line")
        print(ENTRY)
        return 0
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
