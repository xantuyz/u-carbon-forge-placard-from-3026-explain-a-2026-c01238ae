#!/usr/bin/env python3
"""Placard from 3026 — u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.

Writes a single museum wall card (one sentence, 237 characters) to
entry.txt in the output directory. Standard library only, deterministic,
no network, no randomness.

Output-directory convention (program/v1 harness): argv[1] if given, else
MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output.
"""

import os
import sys

PLACARD = (
    "Domesticated floor-cleaning disc, 35 centimetres across, which roamed "
    "the home bumping into chair legs, swallowed charging cables and socks, "
    "and returned to its dock to rest, its owners having given it a name "
    "and thanked it for its work."
)


def output_dir() -> str:
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def validate(text: str) -> None:
    """Enforce the sealed gate before writing: UTF-8, 1-280 chars,
    non-blank, exactly one sentence (one terminal period, no other
    sentence-final punctuation hiding a second sentence)."""
    assert 1 <= len(text) <= 280, f"placard length {len(text)} outside 1-280"
    assert text.strip(), "placard is blank"
    assert text.count(".") == 1 and text.endswith("."), "not exactly one sentence"
    assert not any(ch in text for ch in "?!"), "second-sentence punctuation present"
    text.encode("utf-8")


def main() -> None:
    validate(PLACARD)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(PLACARD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
