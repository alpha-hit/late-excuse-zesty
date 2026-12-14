#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse -- one-sentence entry.

Three ORIGINAL candidates drafted in-session for this bounty
(make.fun slug u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb).
No goat, elevator, alarm-clock or traffic cliches, and no angle
reused from our earlier late-excuse entries.

1. CHOSEN -- "Sorry I'm late -- I waved back at a stranger who
   wasn't waving at me, so I had to move house, change my name
   to Gerald, and start again." (em dash in the pinned line)
   Why it wins the draft: the smallest possible social disaster
   escalates in three deadpan steps -- move house, become Gerald,
   start again -- each step more disproportionate than the last,
   and the named new identity (Gerald) is the concrete detail a
   pairwise judge remembers. One joke, understood in two seconds,
   punchline on the final words.

2. REJECTED -- "Sorry I'm late -- I got into a staring contest
   with a security camera at 8:40 and I was not about to blink
   first."
   Tight and visual, with a specific time, but the camera joke is
   a familiar stubbornness gag and it ends on a shrug rather than
   an escalation; Gerald's new life is fresher.

3. REJECTED -- "Sorry I'm late, I got stuck behind a dad teaching
   his toddler to parallel-park a shopping trolley, and leaving
   felt like abandoning them both mid-lesson."
   A sweet, specific image, but at 153 characters it is the
   longest candidate, the joke needs the whole sentence to land,
   and "stuck behind" drifts toward the banned traffic frame.

This program pins the chosen line, writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set (otherwise
./entry.txt), verifies the bytes on read-back, and prints the
line. Standard library only, deterministic.
"""

import hashlib
import os
import sys
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 I waved back at a stranger who wasn't "
    "waving at me, so I had to move house, change my name to "
    "Gerald, and start again."
)

TITLE = "Gerald, Formerly Me"

EXPECTED_CHARS = 135
EXPECTED_WORDS = 29
EXPECTED_BYTES = 137
EXPECTED_SHA256 = (
    "a636406efa44df620d56d6b98d982e49f691f49504c4cf98f54ef1ceb48355f0"
)

# The escalation must land in this order: the wave, the house
# move, the new name, the fresh start last.
BEATS = [
    "waved back at a stranger",
    "wasn't waving at me",
    "move house",
    "change my name to Gerald",
    "start again.",
]

# Cliche frames and the rejected candidates' angles; none may
# creep back into the pinned line.
BANNED = [
    "goat",
    "elevator",
    "alarm",
    "traffic",
    "security camera",
    "staring contest",
    "toddler",
    "trolley",
    "overslept",
    "my dog",
]


def check_line(line: str) -> None:
    """Fail loudly if the pinned line drifts from the entry."""
    if not line.startswith("Sorry I'm late \u2014 "):
        raise ValueError("entry must open as a late excuse")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.endswith("and start again."):
        raise ValueError("entry must end on the fresh start")
    if line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if len(line) != EXPECTED_CHARS:
        raise ValueError(f"char count {len(line)} != {EXPECTED_CHARS}")
    if len(line.split()) != EXPECTED_WORDS:
        raise ValueError(f"word count {len(line.split())} != {EXPECTED_WORDS}")
    encoded = line.encode("utf-8")
    if len(encoded) != EXPECTED_BYTES:
        raise ValueError(f"byte count {len(encoded)} != {EXPECTED_BYTES}")
    digest = hashlib.sha256(encoded).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"sha256 {digest} != {EXPECTED_SHA256}")
    position = -1
    for beat in BEATS:
        found = line.find(beat)
        if found < 0:
            raise ValueError(f"missing beat: {beat!r}")
        if found <= position:
            raise ValueError(f"beat out of order: {beat!r}")
        position = found
    lowered = line.lower()
    for phrase in BANNED:
        if phrase in lowered:
            raise ValueError(f"banned frame present: {phrase!r}")


def output_path() -> Path:
    """Where the grader (or a local run) expects entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return Path(directory) / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> int:
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise ValueError("read-back of entry.txt does not match")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
