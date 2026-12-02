#!/usr/bin/env python3
"""The Microwave's Best Excuse - make.fun bounty entry.

Writes one line (at most 280 characters) to /output/entry.txt: the excuse
a microwave gives when the food comes out cold but the plate has been
turning the whole time.

The angle: the microwave as a tour guide. It did not heat the food at
all - it gave the soup a full tour of its interior instead, and now
concludes, deadpan, that it must be a museum rather than a kitchen.
No magnetron joke, no lazy-Susan gag, no "heating isn't my job": the
spin is the tour, and the punchline reframes the whole appliance.
"""

import os
from pathlib import Path

LINE = "I gave your soup the full tour of my interior and it still came back cold, so I have decided I am a museum, not a kitchen."

# Competition gate (kit/RULES.txt): one line, at most 280 characters,
# no trailing newline in the output file.
MAX_CHARS = 280


def validate_entry(text: str) -> str:
    """Fail loudly if the entry ever violates the competition gate."""
    entry = text.strip()
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline inside it)")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, must be at most {MAX_CHARS}")
    return entry


def main() -> None:
    text = validate_entry(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text, encoding="utf-8")
    # Post-write check: what landed on disk must be byte-identical to the
    # validated entry — no trailing newline, no encoding surprise.
    on_disk = out.read_bytes()
    if on_disk != text.encode("utf-8"):
        raise ValueError("written entry.txt does not match the validated entry")
    print(f"Wrote {len(text)} chars to {out}:")
    print(text)


if __name__ == "__main__":
    main()
