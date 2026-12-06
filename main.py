#!/usr/bin/env python3
"""What You'd Do With Your Last $100 - variant B: THE BILL + THE TICKET.

Writes one line (<=280 chars) to /output/entry.txt. Deterministic:
no randomness, no time, no network. Stdlib only.
"""

import os

ENTRY = "I'd pay $86 on the electric bill so the lights stay on, then spend the last $14 on a bus ticket to the job interview across town — the math only works once, and I know it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
