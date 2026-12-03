#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week - make.fun entry runner.

The horoscope is stored in entry.txt beside this file. This program loads
it, enforces the bounty limits (at most 20 words, at most 140 characters),
and writes the original bytes verbatim to $MAKEFUN_OUTPUT_DIR/entry.txt
(default: /output/entry.txt).

Exit status is 0 when the entry passes and 1, with an explanation on
stderr, when any limit is broken. Only Python's standard library is used.
"""

import os
import sys
from pathlib import Path

WORD_LIMIT = 20
CHAR_LIMIT = 140


def fail(reason):
    sys.stderr.write("error: %s\n" % reason)
    raise SystemExit(1)


def check(entry, whole):
    if not entry:
        fail("entry is empty or only whitespace")
    if len(whole) > CHAR_LIMIT:
        fail("entry is %d characters, over the %d limit" % (len(whole), CHAR_LIMIT))
    count = len(entry.split())
    if count > WORD_LIMIT:
        fail("entry is %d words, over the %d limit" % (count, WORD_LIMIT))


def main():
    directory = Path(__file__).resolve().parent
    try:
        raw = (directory / "entry.txt").read_bytes()
    except OSError as exc:
        fail("could not read entry.txt: %s" % exc)
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail("entry.txt is not valid UTF-8: %s" % exc)

    # Measure the length on the stripped entry, so a trailing newline in
    # the file does not count toward the 140-character limit.
    check(text.strip(), text.strip())

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        (output_dir / "entry.txt").write_bytes(raw)
    except OSError as exc:
        fail("could not write output: %s" % exc)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
