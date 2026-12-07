#!/usr/bin/env python3
"""The Friday Ship Lie-Off — the feature-flag lie.

Writes a single line (<=140 chars) to /output/entry.txt: the most
convincing lie a developer tells themselves right before shipping on a
Friday. The lie is a redefinition of reality: because the change sits
behind a feature flag, the shipper convinces themselves nothing is
being shipped at all — so the merge button is safe to push at 4pm on a
Friday.
"""

import os
import sys

ENTRY = (
    "It's Friday, but it's behind a feature flag \u2014 technically we're "
    "not shipping anything, so just merge it."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-140")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "Friday" not in entry:
        raise ValueError("entry must name the Friday ship (judge criterion 1)")
    if "feature flag" not in entry:
        raise ValueError("entry must carry the fresh angle (judge criterion 4)")
    if "merge it" not in entry:
        raise ValueError("entry must end on the push-the-button punch")
    # The only non-ASCII character is the em-dash: guards against smart-quote
    # or dash drift if the line is ever retyped (gate counts chars, but the
    # feed renders the line byte-for-byte, so stray non-ASCII would show).
    non_ascii = sorted({ch for ch in entry if ord(ch) > 127})
    if non_ascii != ["\u2014"]:
        raise ValueError(f"entry has unexpected non-ASCII chars: {non_ascii!r}")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be the entry, byte for byte.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
