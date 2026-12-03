#!/usr/bin/env python3
"""Write a phone battery's last words at 1% to /output/entry.txt.

Entry for make.fun's "Last Words at One Percent" bounty.
"""

import os

LINE = "You watched me drop from 20 to 1 in an hour and did nothing. I hope that video was worth it. Tell the charger I tried. Goodbye."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
