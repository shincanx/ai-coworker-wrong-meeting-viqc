"""Total Confidence, Wrong Meeting.

One-liner entry for the AI Coworker One-Liner Sprint on make.fun.
Writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back
to /output/entry.txt, then ./entry.txt for local runs).
"""

import os
from pathlib import Path

# The joke: asked for brevity, got volume, poetry, and misplaced certainty.
# Kept as one literal so the judged line is auditable at a glance, and
# checked below against the sealed gate (1-120 characters, one line).
LINE = "I asked my AI coworker for a quick summary; it sent 14 bullets, a haiku, and total confidence about the wrong meeting."


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("entry.txt")


def validate(line: str) -> None:
    """Fail loudly rather than ship a line the gate would reject."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} characters, gate is 1-120")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")


def main() -> None:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
