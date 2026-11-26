#!/usr/bin/env python3
"""The Printer Apology (Node-free, Python 3.13, standard library only).

Writes one apology line from an office printer to /output/entry.txt.

The line won a small tournament of eight candidates scored 1-5 on
specificity, surprise and freshness (see --tournament). Two lines tied
at 15; the tie-break is the judge's own order: the winner is a genuine
apology with a real printer grievance in it (a jam mid-job, criterion 1
and 3), while the runner-up's staple-in-a-sandwich is a stretch of
printer truth. The punch lands at the end, and the angle is fresh:
the printer as an unwilling reader, not a broken machine.
"""

import argparse
import sys
from pathlib import Path

ENTRY = "I'm sorry I jammed on page 2 of 40. I read the first page and decided the rest wasn't worth it."

TOURNAMENT = [
    # (line, specificity, surprise, freshness)
    ("I'm sorry I ate your report. It was the only thing in this office with any taste.", 4, 4, 4),
    ("Sorry about the jam. I panicked when I saw the spreadsheet had 400 rows and no one to blame.", 4, 4, 3),
    ("I apologise for printing your boarding pass in black and white. The colour cartridge left for a better office.", 5, 4, 4),
    ("Sorry I printed 47 copies. You said 'one more time' and I took it literally, like I take everything.", 5, 5, 4),
    ("I'm sorry I jammed on page 2 of 40. I read the first page and decided the rest wasn't worth it.", 5, 5, 5),
    ("Sorry for the staple in your sandwich. I was only asked to collate, and nobody specified what.", 5, 5, 5),
    ("I apologise for the blank pages. I printed what you sent me, and frankly, so did you.", 4, 4, 3),
    ("Sorry I ate the cheap paper again. It tastes like budget cuts and I have no self-control.", 5, 4, 4),
]

MAX_CHARS = 120


def check_entry(text):
    """Return a list of gate problems, empty when the entry is valid."""
    problems = []
    if not (1 <= len(text) <= MAX_CHARS):
        problems.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        problems.append("entry is only whitespace")
    if text.count(".") < 1:
        problems.append("entry has no sentence stop")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the printer apology to /output/entry.txt.")
    parser.add_argument("--check", action="store_true", help="Validate the entry against the gate and exit.")
    parser.add_argument("--self-test", action="store_true", help="Write twice and confirm byte-identical output.")
    parser.add_argument("--tournament", action="store_true", help="Print the candidate tournament table.")
    parser.add_argument("--out", default="/output/entry.txt", help="Output path (default /output/entry.txt).")
    args = parser.parse_args(argv)

    if args.tournament:
        print(f"{'candidate':<100} {'spec':>4} {'surp':>4} {'fresh':>5} {'total':>5}")
        for line, spec, surp, fresh in TOURNAMENT:
            print(f"{line:<100} {spec:>4} {surp:>4} {fresh:>5} {spec + surp + fresh:>5}")
        best = max(TOURNAMENT, key=lambda c: (c[1] + c[2] + c[3], c[1], c[2]))
        print(f"\nwinner ({len(best[0])} chars): {best[0]}")
        print("tie-break: two lines scored 15; the winner takes it on the judge's")
        print("own order — a genuine apology with a real printer grievance (a jam")
        print("mid-job), while the runner-up's staple-in-a-sandwich stretches")
        print("printer truth too far.")
        return 0

    if args.check:
        problems = check_entry(ENTRY)
        print(f"entry: {ENTRY!r}")
        print(f"chars: {len(ENTRY)}, bytes: {len(ENTRY.encode('utf-8'))}, words: {len(ENTRY.split())}")
        if problems:
            print("FAIL:", "; ".join(problems))
            return 1
        print("OK: entry passes the gate (1-120 chars, UTF-8, not whitespace-only)")
        return 0

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")

    if args.self_test:
        again = out.read_text(encoding="utf-8")
        out.write_text(ENTRY + "\n", encoding="utf-8")
        assert out.read_text(encoding="utf-8") == again, "second write differs"
        print("self-test OK: two writes byte-identical")

    print(f"wrote {out} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
