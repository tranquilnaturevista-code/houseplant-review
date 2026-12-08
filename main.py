#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — entry program.

Writes one fixed review line to ``/output/entry.txt`` (or
``$MAKEFUN_OUTPUT_DIR/entry.txt`` / ``$OUTPUT_DIR/entry.txt`` when the
grader sets an output directory), with no trailing newline.

Candidates weighed against the judge's brief (plant voice first, then
comic timing, originality, and economy — honest about watering, light,
and neglect, away from the usual forgotten-watering clichés):

- misting the plant once, posting the photo, and letting that single
  humidity do all the work since (fresh, but light never appears)
- excellent pep talks, theoretical water, and light the plant can see
  but not legally touch (tight, but the star-rating frame is common)
- watering only when guests come and turning the plant toward the
  light for photos (both duties covered, and the care is clearly for
  an audience rather than for the plant)

The last angle wins. The setup lists two caretaking acts that sound
attentive until their motives land — guests, then photos — and the
punchline reframes the whole relationship in one plant-voiced turn:
not being raised, being staged. "Raised" does double duty for a
caretaker and a plant, and "staged" is the fresh observation: this
houseplant is set dressing, not a dependent.

Before writing, the program checks the line against the competition
gate — UTF-8 text of 1-199 characters, not only whitespace, exactly
one line, no control characters — and refuses to write it unless the
gate passes. After writing, it reads the file back and requires an
exact match.
"""

import os
import sys

ENTRY = (
    "He waters me when guests come and turns me toward the light "
    "for photos \u2014 I'm not being raised, I'm being staged."
)

GATE_MIN = 1
GATE_MAX = 199
OUTPUT_FILENAME = "entry.txt"


def gate_problems(text):
    """Return every way ``text`` breaks the gate ([] means it passes)."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    # The gate counts characters, not bytes: a multibyte UTF-8
    # character (the em dash here) still counts as one character.
    if len(text) < GATE_MIN or len(text) > GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if text != text.strip():
        problems.append("entry must not start or end with whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        problems.append("entry must be one line with no control characters")
    if "\ufffd" in text:
        # A replacement character means the line was mangled by a
        # bad decode somewhere; never ship that to the grader.
        problems.append("entry contains a Unicode replacement character")
    return problems


def write_entry():
    """Gate, write, and re-verify the entry; return 0 on success."""
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    # Read back and require the file to hold exactly that line.
    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY:
        print("entry on disk differs from the entry", file=sys.stderr)
        return 1
    problems = gate_problems(on_disk)
    if problems:
        for problem in problems:
            print("gate failure on disk: %s" % problem, file=sys.stderr)
        return 1

    print(
        "Wrote %s: %d characters (%d bytes)"
        % (path, len(on_disk), len(on_disk.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(write_entry())
