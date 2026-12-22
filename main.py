#!/usr/bin/env python3
"""Write one printer excuse to the make.fun output file.

The line is deliberately specific: a chosen page, a signature deadline,
a rival scanner, and the printer's neglected orange warning light.
"""

import os
from pathlib import Path


LINE = (
    "I printed 46 pages perfectly, then ate page 47, the signature page, "
    "because the new scanner got a dust cover and I've blinked orange "
    "since March."
)


def output_path() -> Path:
    """Return the grader path, with local fallbacks for development."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "entry.txt"


def validate(line: str) -> None:
    """Fail loudly if the entry would break the competition gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")


def main() -> None:
    validate(LINE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {destination}")


if __name__ == "__main__":
    main()
