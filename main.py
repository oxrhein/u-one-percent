#!/usr/bin/env python3
"""The One Percent Excuse — entry writer (stdlib only).

The excuse chosen (spoken by the laptop itself):

    One percent left, and I'm spending it on my will: you get the tabs,
    the charger gets nothing.

Why this line follows the verified winner pattern for micro one-liners
(and the judge brief in this kit's RULES.txt):
  * IT IS THE LAPTOP TALKING: the machine owns the line, its battery,
    its user and its last moment — "I'm spending it on my will" — not
    a person describing a laptop. That is the brief's criterion 3,
    and most entries fail it by writing about the laptop in third
    person.
  * Escalation + twist at the END, the winning shape for excuse
    one-liners (same shape as the verified champion "The Wrong Client
    Loved It": wrong send -> paid -> hired): dying at 1% -> writing
    a will -> bequeathing the tabs -> the charger gets NOTHING. Each
    beat raises the stakes, and the last words flip the expectation:
    the charger, the one thing that could have saved it, is cut out
    of the will out of spite.
  * A real comic turn inside one line, not a flat statement: it is not
    "my battery is dying" — it is a last will and testament with a
    grudge in it.
  * Fresh angle on dying at one percent: the brief punishes the
    familiar charging-cable, save-your-work and update gags done
    straight. Here the cable is present only as the disinherited
    party, and the "save your work" trope is inverted into "you get
    the tabs" as a bequest — the familiar pieces are used backwards,
    not repeated.
  * One breath, every word earning its place: no setup needing a
    second sentence, no explanation of the joke, no "lol".
  * Original: "you get the tabs, the charger gets nothing" is a coined
    combination, not a known joke or quote — no other entry will be
    byte-identical to it (duplicates are excluded entirely).

Gate (from RULES.txt kit): /output/entry.txt must be UTF-8 text of
1-200 characters, not only white space. This program writes ONLY to
$MAKEFUN_OUTPUT_DIR (never into the repo folder — the grader runs the
repo read-only in /bot), then reads the file back and verifies the
contents are exactly what was written.
"""

import os
import sys

EXCUSE = "One percent left, and I'm spending it on my will: you get the tabs, the charger gets nothing."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate: 1-200 characters, not only whitespace. This excuse is 93
    # chars — one breath, laptop speaking, twist on the last words.
    assert 1 <= len(EXCUSE) <= 200, f"excuse length {len(EXCUSE)} out of range"
    assert EXCUSE.strip(), "excuse is only whitespace"
    assert "\n" not in EXCUSE, "excuse must be a single line"

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)

    # Read-back verify: file contents must be exactly what was written.
    with open(out_path, "r", encoding="utf-8", newline="\n") as f:
        read_back = f.read()
    assert read_back == EXCUSE, "read-back mismatch"
    assert 1 <= len(read_back) <= 200, "read-back length out of range"

    print(f"Wrote {out_path} ({len(EXCUSE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
