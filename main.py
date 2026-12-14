#!/usr/bin/env python3
"""Alarm clock excuse entry writer."""

import os
from pathlib import Path

ENTRY = "Every morning for a year Ana has unplugged me at 5:58 and whispered, 'He finally slept' — today I saved her the trip and stayed dark."


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        candidate = Path(raw)
        if candidate.suffix == ".txt":
            return candidate
        return candidate / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
