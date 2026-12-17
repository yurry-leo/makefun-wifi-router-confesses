#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's confession to /output/entry.txt (single line,
at most 200 characters).
"""

import os
import sys

# Revised: "not at random" turns a glitch into a confession, and the
# 14 bulbs on channel 6 make the interference specific and countable.
MESSAGE = (
    "I don't drop at random: every night at 9:03 I quit for 47 seconds "
    "because your microwave, baby monitor, and the neighbor's 14 smart "
    "bulbs all scream on channel 6 at once."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 200, f"entry is {len(line)} chars, limit is 200"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
