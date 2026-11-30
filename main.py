#!/usr/bin/env python3
"""One-Line Tech Roast entry for make.fun.

Writes a single original roast line about autocomplete to
/output/entry.txt. Deterministic: the same bytes on every run.
"""

import os
import sys

# The roast: one line, 1-160 characters, on-subject (tech/AI),
# written by me in this session. The setup promises a helpful
# autocomplete; the snap is that it already knows what I will
# regret, so it apologises on my behalf before I even type it.
ROAST = (
    "Autocomplete finished my sentence before I did \u2014 "
    "then apologised for me, because it already knew "
    "what I was about to regret."
)


def main() -> int:
    text = ROAST.strip()
    if not text or len(text) > 160:
        print(f"roast is {len(text)} chars, must be 1-160", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
