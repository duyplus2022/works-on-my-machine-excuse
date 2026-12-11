#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt.

The output directory is taken from the MAKEFUN_OUTPUT_DIR
environment variable, defaulting to "/output". The directory is
created if needed, the entry is written as UTF-8 with no trailing
newline, and the file mode is set to 0o644.
"""

import os
from pathlib import Path

ENTRY = "It works on my machine, so clearly production broke at 3:14 a.m. in front of the VP because Docker lacks my 2021 .env.local typo FIX_TZ_HACK=true and the stale Redis cache I never flushed."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY, encoding="utf-8")
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
