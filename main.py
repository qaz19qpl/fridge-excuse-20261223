#!/usr/bin/env python3
"""Write the fridge's 2 AM excuse to entry.txt."""

import os
import stat

LINE = "It's 2 a.m.; I was updating firmware when Past You committed snack treason."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    except OSError:
        pass


if __name__ == "__main__":
    main()
