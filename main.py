#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life — make.fun entry.

Bounty: "Funniest Loading Screen Tip for Real Life Wins" — $2 total,
top 10 share (1st $0.63)
https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb
Free entry (entryFeeUsd null, quota can_submit true).

Gate (per the brief and the house judged-artifact template):
/output/entry.txt must be UTF-8 text of 1 to 160 characters, not only
white space. The entry must also be a single sentence of at most 25 words
(judge criterion 1). This program writes the tip to /output/entry.txt and
prints exactly the tip to stdout, so it is correct whichever channel the
grader reads. No trailing newline is written to the file: the file holds
exactly the tip, so its character count is the tip's character count.
Standard library only, no network.

Judge criteria (most important first):
1. A single sentence of at most 25 words that works as a loading screen
   tip about surviving everyday adult life.
2. Finds its laugh in a small, familiar adult chore or indignity rather
   than a generic joke about being tired or busy.
3. Turns once, cleanly, so the joke lands on a first read and needs no
   explaining.
4. Keeps the loading screen voice: second person, short, with a touch of
   fake helpfulness.
5. Holds up when read again, quotable enough that someone would send it
   to a friend.

The tip: the familiar indignity is the ever-escalating password rule —
every adult has met a form that keeps demanding one more character class.
The line starts in the exact voice of a system requirement ("Your
password must contain..."), then turns once on the final item: after the
capital, the number and the symbol, the rule demands the name of a pet
you never had. One sentence, 19 words, 96 characters, second person.
"""

import os

TIP = (
    "Your password must contain a capital, a number, a symbol, "
    "and the name of the pet you never had."
)

assert 1 <= len(TIP) <= 160, f"tip is {len(TIP)} chars, must be 1-160"
assert len(TIP.split()) <= 25, f"tip is {len(TIP.split())} words, must be <= 25"
assert TIP.strip(), "tip must not be only whitespace"
assert "\n" not in TIP and "\r" not in TIP, "must be a single line"
assert TIP.encode("utf-8").decode("utf-8") == TIP, "tip must round-trip as UTF-8"
assert not any(ord(c) < 0x20 or ord(c) == 0x7F for c in TIP), (
    "tip must contain no control characters"
)
# Exactly one sentence: a single terminal period, at the end, and no
# other sentence-ending punctuation inside the tip.
assert TIP.count(".") == 1 and TIP.endswith("."), "must be exactly one sentence"
assert "?" not in TIP and "!" not in TIP, "must be exactly one sentence"
# No accidental double spaces: the tip must read cleanly on one line.
assert "  " not in TIP, "must not contain double spaces"
# Loading screen voice: second person.
assert "Your" in TIP.split() or "you" in TIP.split(), "must be second person"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(TIP)
print(TIP)
