#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan — make.fun entry.

The competition asks for exactly one funny sentence describing what you do
when the Wi-Fi dies completely: no links, no account names, no personal
details, and funny enough to stand alone as a repeatable joke.  A judge
compares entries pairwise on, in order: a funny on-subject plan, a specific
surprising idea rather than a shrug about boredom, staying inside the
limits, clean crisp wording read aloud, and being repeatable to a friend.

Craft notes (why this line, and not the obvious ones)
-----------------------------------------------------
The obvious outage jokes are single-beat and worn smooth: talk to your
family, stare at the wall, restart the router.  This entry instead runs a
rule-of-three escalation through the suddenly-offline house, each beat a
different flavour of rediscovery, then lands a callback:

1. "check the fridge every 10 minutes for respawned leftovers" — the plan
   opens with a concrete, clocked ritual, and "respawned" smuggles video-game
   logic into the kitchen: if the network is down, maybe the leftovers
   reload like loot.
2. "apologize to my houseplants" — the middle beat is the surprise.  Nobody
   expects remorse toward the fern; the apology quietly admits the plants
   were only ever noticed during outages.
3. "introduce myself to my family" — the escalation peaks socially: the
   people in the house have become strangers who require introductions.
   It is the familiar "talk to family" idea, but sharpened into a formal
   self-introduction, which is what makes it a joke rather than a shrug.

The closing clause — "only the fridge light is still online" — calls back
to the first beat and reverses the premise in the final words: something
in the house *is* still online, it is just a light bulb in a cold box.
"Still online" is the punch phrase, so it is kept last, with nothing after
it to dilute the laugh.

The sentence is deliberately kept to 180 characters (the gate allows 240):
long enough for three specific beats and a callback, short enough to read
aloud in one breath and repeat from memory.

What this program does
----------------------
Validates the entry (one line, one sentence, length, required beats in
order, no links or account names), writes it to ``/output/entry.txt``, then
reads the file back and verifies it matches byte for byte.  Standard
library only; no network, no input files, no randomness — every run writes
the identical sentence.
"""

from __future__ import annotations

import os
import re
import sys

# The entry: one sentence, 180 characters.
ENTRY = (
    "When Wi-Fi dies, I check the fridge every 10 minutes for respawned "
    "leftovers, apologize to my houseplants, and introduce myself to my "
    "family; only the fridge light is still online."
)

# The gate accepts 1-240 characters; 180 is this entry's self-imposed cap,
# keeping the line crisp and repeatable.
MAX_CHARS = 180

# The comic beats, in the order they must appear: outage, fridge ritual,
# houseplant apology, family introduction, fridge-light callback.
REQUIRED_BEATS = (
    "Wi-Fi dies",
    "check the fridge every 10 minutes",
    "respawned leftovers",
    "apologize to my houseplants",
    "introduce myself to my family",
    "only the fridge light is still online",
)

# Things the brief forbids: links and account names (an "@" handle).
FORBIDDEN_PATTERNS = (
    re.compile(r"https?://", re.IGNORECASE),
    re.compile(r"www\.", re.IGNORECASE),
    re.compile(r"@\w"),
    re.compile(r"\b\w+\.(?:com|net|org|io|fun|ai)\b", re.IGNORECASE),
)

OUTPUT_PATH = "/output/entry.txt"


def validate(entry: str) -> None:
    """Raise ValueError unless *entry* is one clean, on-brief sentence."""
    if not entry or not entry.strip():
        raise ValueError("entry is empty")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} cap")

    # Exactly one sentence: a single terminal full stop, and no other
    # sentence-ending punctuation anywhere before it.
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    body = entry[:-1]
    if any(mark in body for mark in ".!?"):
        raise ValueError("entry must be one sentence (found inner . ! or ?)")

    for pattern in FORBIDDEN_PATTERNS:
        if pattern.search(entry):
            raise ValueError(f"entry contains a forbidden pattern: {pattern.pattern}")

    # Every beat present, in order, so the escalation and the callback
    # cannot silently break if the line is ever edited.
    cursor = 0
    for beat in REQUIRED_BEATS:
        index = entry.find(beat, cursor)
        if index == -1:
            raise ValueError(f"missing or out-of-order beat: {beat!r}")
        cursor = index + len(beat)


def main() -> int:
    validate(ENTRY)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    # Read back and verify: what the judge sees must be exactly the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise RuntimeError("read-back mismatch: /output/entry.txt != ENTRY")
    validate(written)

    print(f"wrote {OUTPUT_PATH}: {len(written)} chars")
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
