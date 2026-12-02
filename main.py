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


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be empty"
    assert len(text) <= 280, f"entry is {len(text)} chars, must be at most 280"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}:")
    print(text)


if __name__ == "__main__":
    main()
