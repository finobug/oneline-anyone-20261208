"""One Line, Anyone: Advice for a Fresh Start.

Entry for the make.fun bounty u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.
The line gives one piece of advice for a fresh start, in a single sentence of
at most 120 characters.

Angle: continuity. Starting over is editing, not erasing — keep one good thing
from the old life and add one small new thing today.
"""

import os

# Beats of the line, assembled in order.
_BEAT_KEEP = "Keep one good thing from the old life"
_BEAT_ADD = "and add one small new one today"
_BEAT_FRAME = "starting over is editing, not erasing"

MAX_CHARS = 120

ENTRY = f"{_BEAT_KEEP} {_BEAT_ADD} — {_BEAT_FRAME}."


def main():
    line = ENTRY
    if not line.strip():
        raise SystemExit("entry is blank")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over {MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
