#!/usr/bin/env python3
"""The Houseplant's Long Memory — one-line entry for make.fun."""
import sys
from pathlib import Path

LINE = (
    "No rush. I counted the nine days you stepped over my leaf, "
    "so I have started dropping the next one directly in your shoe."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def render(output_path: str) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    return path


def main() -> None:
    render(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_OUTPUT)


if __name__ == "__main__":
    main()
