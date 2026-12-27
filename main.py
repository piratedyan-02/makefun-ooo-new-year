#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "The Funniest Out-of-Office Reply for
New Year's Day" ($2, free entry, closes 2026-12-28 05:50 WIB,
https://make.fun/bounty/u-toan-dinh-the-funniest-out-of-office-reply-for-new-47b1089e),
by @piratedyan-02. One sentence, 1-280 characters. The text is fixed
and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = (
    "Out of office for New Year's Day: after last year I replied to a "
    "client at 12:03 AM with a spreadsheet and 'per my last year,' my "
    "team has hidden my charger until January 2 \u2014 emergencies, "
    "please hold, you will keep."
)


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
