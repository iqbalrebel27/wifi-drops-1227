"""Downstairs Telling the Modem — the router's one-line excuse at 99%."""

import os
from pathlib import Path

LINE = "I dropped you at 99%: the last percent is downstairs telling the modem you said it was the slow one."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
