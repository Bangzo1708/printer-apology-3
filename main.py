#!/usr/bin/env python3
"""The Printer Apology (make.fun, round 3).

Writes exactly one apology line from an office printer to /output/entry.txt.
Deterministic: no input, no randomness, no network. The line is at most
120 characters, plain UTF-8, with no trailing newline.
"""

import os

LINE = "Sorry I ate your report, jammed on the last page, and blamed the cheap paper. In my defence, it tasted terrible."


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} characters, must be 1-120"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
