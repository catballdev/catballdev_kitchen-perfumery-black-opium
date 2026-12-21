"""Emit the recipe card for this make.fun entry.

The card text lives in line.txt next to this script; running the script
writes an identical entry.txt into MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    shutil.copyfile(here / "line.txt", target)
    target.chmod(0o644)


if __name__ == "__main__":
    main()
