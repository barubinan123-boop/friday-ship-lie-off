#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes a single line (one character short of nothing, one lie too many)
to /output/entry.txt: the most convincing lie a developer tells
themselves right before shipping on a Friday.

The line was chosen from seven candidates, each a concrete scene with a
concrete number and a twist landing on a named human. The winner:

    I shipped at 5:58pm telling myself Sara would catch it in QA —
    Sara's on a plane to Bali until Tuesday, and I booked her ticket.

Why this one: the self-deception is exact ("Sara would catch it in QA"),
the scene is concrete (5:58pm, a plane to Bali, Tuesday), and the punch
lands on a named human twice — Sara is gone, and the shipper is the one
who sent her away. No off-by-one, no works-on-my-machine, no rollback
Monday: just a tired shipper outsourcing QA to someone he personally
put on a plane.

Deterministic, no network, no files read outside this repository.
"""

import os

# Why this line won (chosen from 7 candidates): a concrete scene, a
# concrete number, and a twist that lands on a named human twice.
# 5:58pm pins the moment; the plane to Bali until Tuesday makes the
# self-deception exact; and the punch lands on Sara — the shipper
# outsourced QA to the one person he personally put on that plane.
ENTRY = (
    "I shipped at 5:58pm telling myself Sara would catch it in QA \u2014 "
    "Sara's on a plane to Bali until Tuesday, and I booked her ticket."
)


def validate(text: str) -> str:
    """Gate check (mirrors RULES.txt): UTF-8 text of 1-140 characters,
    not only whitespace, and a single line — a newline would break the
    one-liner the judge reads."""
    assert 1 <= len(text.encode("utf-8")) <= 140, "entry must be 1-140 UTF-8 chars"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
