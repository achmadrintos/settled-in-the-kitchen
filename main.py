"""Write the one-line excuse for forgetting to reply to entry.txt."""

import os
from pathlib import Path


def excuse() -> str:
    parts = [
        "Sorry, I answered your text out loud in the kitchen,",
        "nobody objected,",
        "so I assumed we'd settled it.",
    ]
    return " ".join(parts)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    return default if default.is_dir() else Path.cwd()


def main() -> None:
    line = excuse().strip()
    assert "\n" not in line
    assert line == " ".join(line.split())
    assert 1 <= len(line) <= 200
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
