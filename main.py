"""Emit this entry's one-line wallet review.

The program is deliberately tiny and offline: it writes a single
review line into the output directory the grader provides.
"""

import os
from pathlib import Path

REVIEW = (
    "★★☆☆☆ I carried his last $6 through 3 no-spend weekends, "
    "then watched him tap to pay $47 at 2:13 a.m. for a candle "
    "called Financial Discipline. Instant service, zero dignity. "
    "Would not return."
)


def main() -> None:
    """Write the review to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    if not 1 <= len(REVIEW) <= 199:
        raise SystemExit(f"review is {len(REVIEW)} characters; limit is 199")
    if "\n" in REVIEW or not REVIEW.strip():
        raise SystemExit("review must be one non-empty line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(REVIEW + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != REVIEW:
        raise SystemExit("written entry does not match the review line")


if __name__ == "__main__":
    main()
