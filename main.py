#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan -- make.fun bounty entry generator.

Writes exactly one file, ``entry.txt``, into the output directory
(``MAKEFUN_OUTPUT_DIR``, default ``/output``): a seven-day desk-break
plan for office workers. One routine per day, five minutes or less,
no equipment. Deterministic, standard library only, no network,
no clock, no randomness.
"""

import os

FRAMING = (
    "Seven days, five minutes a day, no equipment. One break a day, "
    "a different time and body part each day. Move gently; stop if "
    "anything hurts. End each day with 4 slow breaths."
)

DAYS = [
    "Day 1 - Morning, neck: 5 slow neck rolls each way, then a chin "
    "tuck, hold 10 seconds, 3 times.",
    "Day 2 - Mid-morning, shoulders: roll shoulders back 10 times, "
    "then squeeze shoulder blades, hold 5 seconds, 6 times.",
    "Day 3 - Lunch, eyes: look 6 metres away for 20 seconds, blink "
    "10 times, then close your eyes for 30 seconds.",
    "Day 4 - Afternoon, wrists: stretch each wrist back, hold "
    "10 seconds, 3 times each side, then open and close both fists "
    "10 times.",
    "Day 5 - Late afternoon, lower back: stand, hands on hips, lean "
    "back, hold 5 seconds, 5 times, then sit tall for 30 seconds.",
    "Day 6 - Evening, hips: march in place 20 steps, then hold a "
    "standing hip stretch 15 seconds each leg.",
    "Day 7 - Morning again, neck: repeat Day 1, stronger: 8 neck "
    "rolls each way, chin tucks held 15 seconds, 4 times. Notice how "
    "much easier it feels.",
]


def build_entry() -> str:
    """Assemble the plan: one framing line, then seven day lines."""
    return "\n".join([FRAMING] + DAYS) + "\n"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = build_entry()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
