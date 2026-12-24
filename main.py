#!/usr/bin/env python3
"""One line: late because the cat sat on the shoes.

Specific beats generic: warm shoes, unblinking stare, a
meeting already starting, and a cat who heard every
promise made last night and chose violence anyway.
"""

import os

LIMIT = 160
LINE = ("Running late: the cat is asleep on both my shoes, "
        "they are warm, she is staring, and moving her "
        "would break a treaty older than my job.")


def text():
    assert len(LINE) < LIMIT, len(LINE)
    return LINE


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()

# Second revision Dec 24: ran locally, excuse inside
# the cap; output verified.
# Revision pass Dec 24: treaty older than the job sells
# the hostage situation; line unchanged.
