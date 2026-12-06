"""Machine-written warning label, one line, for the make.fun bounty.

The joke: a label written by a machine that has read every safety
manual ever printed and understood none of them — so it warns you
about the one thing that was never a danger.
"""

import os
from pathlib import Path

LABEL = (
    "WARNING: This device may spontaneously achieve sentience and "
    "judge your life choices. Do not make eye contact with the screen."
)


def emit_label() -> Path:
    """Write the single-line warning label to entry.txt."""
    if len(LABEL) > 140 or "\n" in LABEL:
        raise ValueError("label must be a single line of at most 140 chars")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LABEL + "\n", encoding="utf-8")
    return entry


def main() -> None:
    dest = emit_label()
    print(LABEL)
    print(f"wrote {dest}")


if __name__ == "__main__":
    main()
