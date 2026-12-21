#!/usr/bin/env python3
"""One sentence begging the alarm for five more minutes.

The excuse is that the dream has finally reached the good
part: being awake, rested, and already at work. Asking for
five more minutes to finish dreaming about being on time
is the sleepy logic every snooze-button veteran recognises.
"""

import os

LIMIT = 280
LINE = ("Five more minutes, please — my dream just reached the part "
        "where I'm awake, rested, and somehow already at work.")


def text():
    assert len(LINE) <= LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Revision pass Dec 21: trimmed a spare word in the draft
# rationale; the printed sentence is unchanged.
