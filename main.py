#!/usr/bin/env python3
"""Write the one-line entry for the Turn $25 Into More in 7 Days bounty.

The program is deterministic and uses only the standard library. It writes
the entry text to /output/entry.txt, the path the competition gate reads.
"""

import os
import sys

LINE = (
    "Today: $18 bucket, car soap, microfiber towels, glass cleaner + $7 flyers; "
    "knock 40 homes with dirty driveway cars, sell $35 exterior wash+windows, "
    "2/day for 6 days = $420 cash by day 7; if day 1 flops, drop to $25 and add free vacuum."
)


def output_path():
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 240:
        sys.exit(f"entry must be 1..240 characters, got {len(text)}")
    if "\n" in text:
        sys.exit("entry must be one line")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
