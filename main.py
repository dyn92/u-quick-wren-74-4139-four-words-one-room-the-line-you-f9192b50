#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech to /output/entry.txt: a sentence said
out loud in a room and immediately regretted. Pure Python standard
library; no third-party packages, no network, no input files.

The line: "I thought you'd left."
Four words. The speaker had been talking freely, sure the room was
empty of the one person it mattered to -- then the door opened. The
regret is the whole sentence: it is only said once the person is
standing right there.
"""

import os

LINE = "I thought you'd left."


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
