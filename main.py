#!/usr/bin/env python3
"""Text From Dad.

Writes one line into entry.txt: a dad relays Mom's hello and
the wifi password, which is the dog's name plus the year the
family got him, and swears the kid to secrecy from his brother.
"""
import os
from pathlib import Path

LINE = (
    "Your mother says hi. Wifi password is still the dog's name "
    "plus the year we got him. Do not tell your brother."
)


def main() -> None:
    # The gate accepts 1 to 160 characters; this line is 110.
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
