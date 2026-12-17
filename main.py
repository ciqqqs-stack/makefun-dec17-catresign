"""Emit the cat's one-line resignation for this bounty.

The formal-but-feline sentence below is kept word for word. Executing
this module writes it, followed by a newline, to entry.txt in the
directory given by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
from pathlib import Path

ENTRY = 'I hereby resign from this household, effective immediately: 6 a.m. breakfast duty was never in my contract, and the red dot is unpaid overtime.'


def main() -> None:
    """Write the resignation line to the configured output directory."""
    assert 100 < len(ENTRY) < 250, "cat-resignation entry length drifted"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
