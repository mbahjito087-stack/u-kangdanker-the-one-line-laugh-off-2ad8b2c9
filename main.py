#!/usr/bin/env python3
"""The One-Line Laugh-Off — one-line entry.

The joke: you ask your smart home to dim the lights, and it dims your
bank balance instead — a smart home that takes "dim" a little too
literally, and a wallet that pays the price. The program writes that
single sentence to /output/entry.txt, exactly as the gate expects:
UTF-8 text, 1 to 200 characters, one sentence, no trailing newline,
so the file is byte for byte the sentence itself.
"""

import argparse
import os
import sys

LINE = "I asked my smart home to dim the lights, and it dimmed my bank balance instead."

DEFAULT_OUTPUT = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """The gate only accepts 1-200 characters of real text, one sentence.

    The line must be exactly as written: no leading or trailing white
    space, no doubled spaces, exactly one sentence ending in a period.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "line must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip():
        raise ValueError("line must not have leading or trailing white space")
    if "  " in text:
        raise ValueError("line must not contain double spaces")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("line must be exactly one sentence")
    text.encode("utf-8")


def write_entry(text, path):
    """Write the sentence byte for byte, no trailing newline added."""
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read back and prove the file is byte for byte the sentence itself:
    # no trailing newline, no encoding surprise, deterministic every run.
    with open(path, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise ValueError("entry file does not match the line byte for byte")


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the one-liner to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help="where to write the line (default: %(default)s)",
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=None,
        help="where to write the line (overrides --output)",
    )
    args = parser.parse_args(argv[1:])
    write_entry(LINE, args.path or args.output)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
