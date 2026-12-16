#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze to entry.txt."""

import os
from pathlib import Path

# Final polish: the excuse is loyalty to a terrible deal past-me negotiated.
LINE = "I hit snooze because 6:47 Me promised 6:56 Me would handle everything, and I refuse to break that contract."


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
