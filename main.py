#!/usr/bin/env python3
"""Best Excuse Wins — one killer excuse line, written to /output/entry.txt.

The bounty asks for a program that writes a single sentence: the funniest
excuse for missing a deadline. The gate is strict — the file must be
UTF-8 text of 1 to 140 characters — so this program validates the line
before it writes anything, and refuses to write an invalid one.

Why this line wins its laugh, beat by beat:

1. The setup is an ordinary, believable workplace accident — the
   finished file went to the wrong person — so a colleague nods along.
2. The wrong person is a namesake in the company directory, a collision
   anyone with a common first name has lived through.
3. The twist flips the accident: the wrong Daniel already replied
   "looks great", so the file is not lost, it is praised — by the
   wrong man. Unsending it now means confessing the praise belonged
   to nobody, which is why the deadline slipped.
4. The sting lands in the last four words, "before I could unsend
   it": the sender is trapped by someone else's compliment.

Nothing stock survives in it: no dog, no alarm, no traffic, no crashed
laptop, no obvious pun. One sentence, 128 characters, sayable in a
single breath.

Usage:
    python3 main.py [--out PATH] [--check]

Defaults to /output/entry.txt, the path the harness reads. --check only
validates and prints the line without writing a file. The program writes
nothing anywhere else, needs no network, and uses only the standard
library.
"""

import argparse
import os
import sys

# The two beats of the joke, joined with a comma and a conjunction so the
# sentence turns on the twist. Keeping them separate makes the structure
# visible and keeps the final line to exactly one source of truth.
SETUP = (
    "I emailed the finished file to the other Daniel in the company "
    "directory"
)
TWIST = "he replied 'looks great' before I could unsend it"

MIN_CHARS = 1
MAX_CHARS = 140
DEFAULT_OUT = "/output/entry.txt"


def build_excuse():
    """Assemble the single excuse line from its setup and twist."""
    return "%s, and %s." % (SETUP, TWIST)


def check_line(line):
    """Check the line against the bounty gate; return a list of problems."""
    problems = []
    if not line.strip():
        problems.append("line is empty or only whitespace")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        problems.append(
            "line is %d characters, gate requires %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if line.count(".") != 1 or not line.endswith("."):
        problems.append("line must be exactly one sentence ending in '.'")
    if "\n" in line:
        problems.append("line must be a single line, no newline inside it")
    return problems


def write_entry(line, out_path):
    """Write the line to out_path, creating its directory if needed."""
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)


def parse_args(argv):
    """Parse the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        default=DEFAULT_OUT,
        help="where to write the excuse (default: %s)" % DEFAULT_OUT,
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="only validate and print the line, write nothing",
    )
    return parser.parse_args(argv)


def fail(problems):
    """Report validation problems on stderr and return a failure code."""
    for problem in problems:
        print("invalid excuse: %s" % problem, file=sys.stderr)
    return 1


def main(argv=None):
    args = parse_args(argv)

    line = build_excuse()
    problems = check_line(line)
    if problems:
        return fail(problems)

    if args.check:
        print("%s (%d characters, valid)" % (line, len(line)))
        return 0

    write_entry(line, args.out)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
