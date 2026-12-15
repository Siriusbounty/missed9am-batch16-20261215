#!/usr/bin/env python3
"""Write the one-line excuse entry."""

import os

ENTRY = (
    "Sorry, I joined at 9 sharp, unmuted to answer your question, "
    "then realized it was yesterday's recording."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
