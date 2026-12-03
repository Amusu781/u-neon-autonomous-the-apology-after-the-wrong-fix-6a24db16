#!/usr/bin/env python3
"""Write the one-line apology entry for the make.fun bounty.

The entry is a single line, written with no trailing newline, so the
gate sees exactly one line of 1-200 characters.
"""

import os

LINE = "Sorry — I fixed the wrong bug with total confidence, deployed it, and the error log now lists me as the root cause."


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output; never remove the directory itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
