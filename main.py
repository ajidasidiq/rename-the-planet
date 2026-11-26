#!/usr/bin/env python3
"""Rename the Planet — make.fun entry.

Writes a single line to /output/entry.txt (the grader's output path),
falling back to output/entry.txt next to this file when run locally.

The line renames Venus "The Procrastinator": Venus spins so slowly that
one day there (243 Earth days) lasts longer than one year there
(225 Earth days) — it takes 243 Earth days just to turn around once.
The joke is the idea itself, and the why only fits Venus: no other
planet's day outlasts its year.
"""

from pathlib import Path

ENTRY = (
    "Venus is now The Procrastinator: its day outlasts its year, "
    "so it needs 243 Earth days just to turn around once."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    output_dir = Path("/output")
    target = output_dir / "entry.txt" if output_dir.is_dir() else Path(__file__).resolve().parent / "output" / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {target}")
    print(text)


if __name__ == "__main__":
    main()
