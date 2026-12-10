#!/usr/bin/env python3
"""One Line, One Whole Story — entry v2.

Writes a single line holding a complete tiny story to /output/entry.txt.

The line is one sentence: a whole childhood compressed into one word.
"Hold on" starts as Dad's brush-off — the thing he says while he is busy —
and returns at the end as his son's plea, the same words with their
meaning turned inside out. The history (dinners, games, bedtime stories,
one more email, one more call) earns the flip; the hospital hand and the
whispered word are the ending.
"""

from pathlib import Path

LINE = (
    '"Hold on," Dad said at every dinner, every game, every bedtime story '
    "\u2014 one more email, one more call \u2014 until the night I held his "
    'hand in the hospital and whispered it back: "Hold on."'
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts UTF-8 text of 1-240
    # characters, one line, not only whitespace. Fail loudly here rather
    # than shipping an invalid entry.
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, gate allows 1-240"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    LINE.encode("utf-8")

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
