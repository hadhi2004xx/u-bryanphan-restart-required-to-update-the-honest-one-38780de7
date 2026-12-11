#!/usr/bin/env python3
"""Write the honest restart popup line to the entry file.

One plain-text line, at most 199 characters, byte-identical
on every run. Stdlib only, no network, no randomness.
"""
import os
from pathlib import Path

LINE = (
    "Restart required: honestly, we waited until you had 40 tabs "
    "and an unsaved final_FINAL_v3 to move one icon. "
    "[Restart now] [Ambush me mid-presentation]"
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
