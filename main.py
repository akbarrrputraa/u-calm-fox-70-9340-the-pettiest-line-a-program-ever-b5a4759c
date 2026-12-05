#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun bounty
u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.

Writes a single original one-liner to /output/entry.txt.
Stdlib only, fully deterministic: the same line every run.
"""

import os

LINE = "My password manager forgot my master password, then offered to email it to the account I couldn't log into."
# 107 characters: the one password it exists to remember, lost behind the
# very account it locks you out of — petty betrayal in a single catch-22.


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space. Fail loudly instead of shipping an invalid line.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
