#!/usr/bin/env python3
"""Forty-Seven Copies of Teh: a printer files its evidence.

Every office has a Dave, and every Dave has a typo he would
rather blame on the machine. This printer has heard the
accusation once too often. It did not jam out of tiredness,
and it did not jam because the paper was damp, or because
Tray 2 was empty, or because Mercury was doing whatever
Mercury does to office equipment. It jammed at 8:58, two
minutes before the meeting, because that is when Dave
pointed at the screen, pointed at the printer, and said
the word "teh" was somehow the printer's fault.

So the printer did what any wronged employee does. It
kept receipts. Forty-seven copies of them. One copy is a
correction. Forty-seven copies is an exhibit. Stapled to
a performance review, they stop being a joke about a
typo and become a personnel file with page numbers.

That is the whole mechanism of the line, and it runs on
one institution only: the HR hearing. Dave is the
adversarial second character, the man who blamed the
machine. The punch is not a mood, not embarrassment, not
panic. The hearing has already been scheduled. The
paperwork exists. The stapler has done its work and
cannot undo it. Somewhere in a folder, forty-seven
identical pages are waiting for a meeting Dave did not
know he was having.

Mechanically, this program assembles the line from its
clauses, validates the one-line gate of 1 to 160
characters of UTF-8 text, and writes it with no trailing
newline to entry.txt inside the directory named by the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to
/output. The file is made world-readable with mode 0644
so the grader can read it whatever user the sandbox runs
as. Standard library only, no network, no randomness:
the same line every run, because the printer would file
exactly this evidence every single time it was asked.
"""

import os
import stat
import sys
from pathlib import Path

# The line is built clause by clause so each beat of the
# hearing is visible in the source, in filing order.
# First the jam and the
# clock: 8:58, two minutes before it matters. Then Dave
# and his accusation, the typo he tried to outsource.
# Then the evidence, forty-seven copies deep, stapled
# where evidence belongs. Last, the institution moves:
# HR has already scheduled the hearing, and no amount of
# unplugging the printer will un-schedule it now.
CLAUSES = [
    "I jammed at 8:58 because Dave blamed me for his typo,",
    "so I printed 47 copies of 'teh,'",
    "stapled them to his review,",
    "and HR has already scheduled the hearing.",
]


def build_line() -> str:
    """Join the clauses into the printer's single excuse.

    The clauses are joined with single spaces and nothing
    else, because an excuse with exhibits does not need
    decoration. What the reader receives is one breath:
    the jam, the blame, the forty-seven copies, and the
    hearing that is already on the calendar.
    """
    return " ".join(CLAUSES)


def validate(line: str) -> None:
    """Enforce the gate: one line, 1-160 characters, real text.

    The competition gate accepts a single line of between
    one and one hundred sixty characters of valid UTF-8
    text that is not only white space. Anything else is
    refused here, before writing, so the program can
    never produce an entry the sealed scorer would mark
    invalid. The printer may be petty, but it is precise.
    """
    if not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-160")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    """Build the line, validate it, and write the entry file.

    The output directory comes from the MAKEFUN_OUTPUT_DIR
    environment variable and defaults to /output, which
    is where the grader looks for the entry. The text is
    written with no trailing newline, because the entry
    is exactly the line and not one byte more, and the
    file is made world-readable with mode 0644 so that
    any user the sandbox runs as can read the evidence
    back and grade it. Running the program twice writes
    the same bytes twice; there is no state and nothing
    to clean up, unlike Dave's review folder.
    """
    line = build_line()
    validate(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the entry is exactly the line.
    out_path.write_bytes(line.encode("utf-8"))
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
