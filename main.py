#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

program/v1: writes ONE line (gate: 1-280 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The cat is not sorry: it frames the knock-over as a scientific
peer review, with a deadpan verdict and a threat to repeat it.
"""
import os
from pathlib import Path

# Final line, tightened on revision: the mug's arrogance sets it up,
# "peer review" is the twist, and the last clause is the cat's
# unrepentant sign-off. Specific, quotable, unmistakably feline.
TEXT = (
    "Your mug was sitting there acting unbreakable, so I ran a peer "
    "review from the table's edge. Conclusion: breakable. I regret "
    "nothing and would publish again."
)
MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    assert "\n" not in TEXT and TEXT == TEXT.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
