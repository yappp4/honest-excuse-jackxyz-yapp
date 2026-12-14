# SPDX-License-Identifier: MIT
"""Write one honest excuse line for a missed deadline."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I finished 90% on Tuesday, spent Wednesday making a 3-slide "
    "deck about that 90%, then reopened the file 17 minutes ago and found "
    "the last 10% was the entire job."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
