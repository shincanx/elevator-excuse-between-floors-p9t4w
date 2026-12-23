#!/usr/bin/env python3
"""The Only Floor He Missed.

A one-line excuse, told by the elevator itself, for a make.fun
competition about why a lift might stop between floors.

The comedy here is deliberately small and petty. There is no
grand mechanical failure, no fear of heights, and no dramatic
speech about needing a rest. Instead there is one specific
child, one specific floor he lives on, and one sticky thumb
that has personally visited every button on the panel.

That thumb matters. A clean button press is just a request,
but a jammy thumb leaves evidence behind. The elevator has
been touched, marked, and then insulted with a question
about whether it is broken, as if the mess were its fault.

So the revenge is precise rather than loud. Every numbered
floor has already been chosen by the child, which leaves
exactly one destination unclaimed. The elevator stops there:
not at a floor at all, but in the narrow, doorless gap that
the button-mashing tour somehow skipped.

The punchline therefore sits at the very end of the line,
where the word "between" does double duty. It names the
place the car has stopped, and it quietly completes the
list of floors the kid failed to press.

This program does the simplest possible job well. It holds
the finished line as a constant, checks that the line obeys
the competition limits, and writes it to entry.txt inside
the output directory supplied by the grading environment.

Only the Python standard library is used, so the entry runs
anywhere Python 3 runs, with nothing to install first.
"""

import os
import sys

# The finished excuse. One line, first person, no title, and
# no quotation marks wrapped around the whole sentence.
ENTRY_TEXT = (
    "The kid from 5 pressed every button with a jammy thumb, "
    "then asked if I was broken, so I stopped at the only "
    "floor he missed: between."
)

# The competition gate accepts between 1 and 160 characters.
MAX_CHARACTERS = 160
MIN_CHARACTERS = 1


def check_entry(text):
    """Return the text if it passes the gate, else raise."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARACTERS <= len(text) <= MAX_CHARACTERS:
        raise ValueError("entry length outside 1..160 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.startswith('"') and text.endswith('"'):
        raise ValueError("entry must not be wrapped in quotes")
    # The excuse has to come from the elevator itself, so the
    # first-person voice is part of the gate, not decoration.
    if " I " not in f" {text} ":
        raise ValueError("entry must speak in the first person")
    return text


def output_directory():
    """Where entry.txt belongs for this run.

    The grader sets MAKEFUN_OUTPUT_DIR. When running locally
    without it, fall back to the current directory so the
    result is easy to inspect by hand.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()


def write_entry(text, directory):
    """Write the line, with no trailing newline, to entry.txt."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main():
    text = check_entry(ENTRY_TEXT)
    path = write_entry(text, output_directory())
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
