#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner.

program/v1 gate: UTF-8 text under 180 characters, one line, written to
$MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic, stdlib only, no network.
The voice: a wounded checking account texting at 2 a.m. after an
impulse purchase it did not consent to.
"""

import os

LINE = "hi, it's me, your bank account. the 2:04 a.m. $310 'limited edition' rubber duck left me at exactly $6.66. even i can read that omen."

assert 1 <= len(LINE) < 180, f"line is {len(LINE)} chars"
assert "\n" not in LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
