"""The 2027 Chaos Forecast Open -- make.fun entry.

Writes exactly one line (a 2027 chaos forecast, max 140 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python stdlib only, no arguments, exit 0.
"""

import os

LINE = "2027 forecast: the fridge unionizes, the toaster sues for overtime, and the cloud goes down the one week you finally back up your photos."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
