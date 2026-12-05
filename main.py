#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry program.

Writes a four-line original game pitch (Name / Hook / Core loop /
Why replay) to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Pitch chosen by structured scoring of 12 candidates (see scoring.md):
"The Complaints Department of the Afterlife" scored 20/20 — the only
perfect score. Replayability is the judge's first criterion, and this
pitch names a concrete cross-run mechanism: every ruling rewrites one
rule of the afterlife, so the rulebook in run 100 is one the player
wrote. 382 chars / 67 words — inside the 800-char / 120-word gate.
"""

import os

ENTRY = (
    "Name: The Complaints Department of the Afterlife\n"
    "Hook: Ghosts file complaints, and you are the clerk who has to fix eternity's paperwork.\n"
    "Core loop: Read a ghost's complaint, pick one of three rulings, and stamp it before the queue timer runs out.\n"
    "Why replay: Every ruling rewrites one rule of the afterlife, so the rulebook you play by in run one hundred is one you wrote yourself."
)

MAX_CHARS = 800


EXPECTED_LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def main():
    lines = ENTRY.split("\n")
    assert len(lines) == 4, f"expected exactly 4 lines, got {len(lines)}"
    assert all(line.strip() for line in lines), "no line may be blank"
    # Second pass: each line must carry its required label in order, so a
    # missing Name/Hook/Core-loop/Why-replay line can never slip through.
    for line, label in zip(lines, EXPECTED_LABELS):
        assert line.startswith(label), f"line must start with {label!r}: {line!r}"
    assert not ENTRY.endswith("\n"), "entry must not end with a trailing newline"
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Write-back verification: what landed must be byte-identical.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.split())} words, 4 lines")


if __name__ == "__main__":
    main()
