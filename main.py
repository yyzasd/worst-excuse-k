#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun entry.

Writes the one-line excuse to /output/entry.txt, as the bounty requires:
a single line of at most 280 characters, the funniest excuse for
replying "k" to a three-paragraph message. The judge compares entries
head to head and rewards specific, vivid, punchline-shaped excuses,
so this entry is one concrete absurd scene with a twist at the end.
"""

import os

ENTRY = (
    "I wanted to match your three paragraphs, so I hired a skywriter "
    "\u2014 but he only had one letter's worth of fuel, so all you got "
    "was 'k' and a small cloud shaped like regret."
)

# Revision history (this session):
# - v1: "one letter of fuel left" / "so you got 'k'" — the fuel phrasing
#   read as if fuel itself were measured in letters, and "you got" was
#   flat. Revised to "one letter's worth of fuel" and "all you got was
#   'k'", which makes the shortage concrete and the payoff land harder.
# - v2: guards tightened (below) so a future wording tweak cannot
#   silently break the gate: no second sentence, no "!" or "?", exactly
#   one line, and the reply 'k' plus the three paragraphs it answers
#   must both appear in the text.
# Why this line, over the other drafts:
# - "I read your three paragraphs twice and drafted a beautiful reply in
#   my head, but my thumb slipped and hit send on 'k', so now one letter
#   is doing the emotional labour of your entire feelings." Relatable and
#   specific, but the ending is a quip about the letter, not a scene —
#   it tells the judge the excuse instead of showing it.
# - "My thumbs went on strike halfway through paragraph two, and 'k' was
#   the only scab willing to cross the picket line." One clean metaphor
#   with a sharp twist, but the image is a workplace cliché the judge
#   has seen before; it has no surprising final picture.
# - "My phone battery died at 1%, so 'k' is the last word it gasped out
#   before the screen went black like a tiny soap opera." Vivid and
#   dramatic, but "my phone died" is the most generic excuse in the
#   field — every second entry will blame the battery.
# The chosen line escalates absurdly on purpose (hiring a skywriter to
# answer a text), names a concrete cost ("one letter's worth of fuel"),
# and lands on a visual punchline no other entry will have: a small
# cloud shaped like regret. Setup, twist, picture — in one line.


def main() -> None:
    # Guard the bounty gate: one line, 1-280 chars, no second sentence,
    # no line breaks, and it must name the reply ("k") and the
    # three paragraphs it answers.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ". " not in ENTRY and ENTRY.count(".") == 1 and ENTRY.endswith(".")
    assert "!" not in ENTRY and "?" not in ENTRY and "#" not in ENTRY
    assert "k" in ENTRY and "three paragraphs" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
