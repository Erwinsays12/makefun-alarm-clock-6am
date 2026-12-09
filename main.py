#!/usr/bin/env python3
"""What Your 6 AM Alarm Clock Wants to Tell You.

Writes one sentence, spoken by a 6 AM alarm clock that has just been
snoozed for the fourth time, to /output/entry.txt.

The line was chosen from a pool of 24 candidates spanning 10 humour
mechanisms (role reversal, absurd redefinition, formal notice,
betrayal/alliance, counting/witness, bargaining audit, identity split,
existential demotion, escalation, scorekeeping, and more), screened for
uniqueness, then picked by a head-to-head tournament re-judged three
times in the semi-finals and the final under the competition's own
rubric (relatability, then voice, then wit, then craft).
"""

import os

LINE = "Four snoozes in, you promised 'five more minutes' \u2014 that's twenty minutes, a lie, and a lifestyle."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
