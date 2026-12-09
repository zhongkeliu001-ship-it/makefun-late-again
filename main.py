#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one line: the funniest single excuse for arriving late,
one sentence under 140 characters, to /output/entry.txt.
Standard library only; deterministic.
"""

import os
from pathlib import Path

EXCUSE = (
    "My neighbour's parrot learned to mimic my alarm, "
    "so I slept through the real one and woke to a bird "
    "yelling 'five more minutes'."
)


def main() -> None:
    assert EXCUSE.strip(), "excuse must not be blank"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert len(EXCUSE) <= 140, (
        f"excuse is {len(EXCUSE)} chars, over the 140-char limit"
    )
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
