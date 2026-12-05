#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes one line (187 characters) to /output/entry.txt:
an alarm clock's resignation letter to the owner who keeps
hitting snooze. Pure standard library only.
"""

import os

LINE = (
    "I resign, effective Monday: after 4,127 snoozes I no longer believe "
    "your 6 a.m. exists, so I hand my duties to the sunrise, which has "
    "never asked for nine more minutes. \u2014 Your Alarm Clock"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print("wrote {} ({} chars)".format(path, len(LINE)))


if __name__ == "__main__":
    main()
