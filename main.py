#!/usr/bin/env python3
"""Copy the entry image to entry.png for the make.fun grader."""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    data = (here / "cat.png").read_bytes()
    assert len(data) <= 1_048_576
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out) if out else (Path("/output") if Path("/output").is_dir() and os.access("/output", os.W_OK) else Path("./output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
