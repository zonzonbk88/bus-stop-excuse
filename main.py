#!/usr/bin/env python3
"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

Writing V2.1 pass. Candidates across different comic mechanisms:
  timetable  "I saw you waving, but my timetable says this stop only
              exists if I am already four minutes late, and today I
              was cruelly on time."
  mirror     "Sorry, I was checking my left mirror to see if my route
              number was still on straight, and by the time I looked
              back you were already a memory in it."
  cord       "The man in seat nine pulled my cord, unpulled it, then
              pulled it again, so I assumed your stop was a group
              project and kept driving."
  warm       "My engine was finally warm, my brakes were finally
              quiet, and stopping for one waving human felt like
              ruining the first good mood I have had since the depot."
  crowded    "I counted forty-three passengers, two strollers, and one
              man eating soup, and decided your waving arm was the
              one problem I could solve by leaving."
  wounded    "You only wave when you need me, never when I pass empty
              at midnight, so today I let the timetable have you."
  deadpan    "In my defense, nobody pulled the cord for your stop,
              including, technically, you."
  driver     "My driver was reading the duty roster on his phone, I was
              reading the road, and somehow you were the only one of
              us doing your job."

Pairwise tournament: crowded beats timetable (a counted load of real
passengers over an abstract schedule), beats cord (the soup is a
sharper everyday detail than the seat-nine gag), and beats deadpan in
the final (the cord line is neat, but it blames the rider, while the
crowded bus has a smug personality of its own and a turn that lands
on the last words). Polish pass cut the counting setup down and moved
the fragility comparison to the very end of the sentence.

Gate: validate() enforces the brief before anything is written -- a
single sentence of 1-280 chars on one line, no surrounding
whitespace, UTF-8 encodable -- and main() reads the written file
back and asserts it matches ENTRY exactly. Writes the bus's excuse
to /output/entry.txt, falling back to entry.txt next to this file
when /output is not writable. Stdlib only.
"""

import os
import sys

ENTRY = (
    "I saw you waving, but I had forty-three passengers, two "
    "strollers, and a man balancing soup on his knees, and the "
    "soup looked more fragile than you."
)


def validate(entry: str) -> None:
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= 280, f"entry must be 1-280 chars, got {len(entry)}"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.strip(), "entry must not be only whitespace"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert entry.endswith("."), "entry must be one finished sentence"
    assert entry.count(". ") == 0, "entry must be a single sentence"
    entry.encode("utf-8")  # raises if not encodable


def write_entry(entry: str) -> str:
    """Write to /output/entry.txt, else entry.txt beside this file."""
    candidates = [
        os.path.join("/output", "entry.txt"),
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"),
    ]
    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(entry + "\n")
            return path
        except OSError as exc:  # /output missing or not writable -> fallback
            last_error = exc
            continue
    raise OSError(f"could not write entry.txt anywhere: {last_error}")


def main() -> int:
    validate(ENTRY)
    path = write_entry(ENTRY)
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "written file does not match ENTRY"
    assert written.rstrip("\n") == ENTRY, "entry mismatch after read-back"
    print(ENTRY)
    print(f"{len(ENTRY)} chars")
    print(f"written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
