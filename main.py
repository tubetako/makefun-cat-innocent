#!/usr/bin/env python3
"""Cat Is Innocent: copy the entry image to entry.png for the grader.

The artwork ships in this repository as cat.png (1024x1024, under
1 MiB): an orange cat sitting in exaggerated innocence while a trail
of flour pawprints leads from a tipped flour bag to its one white
paw. One clue carries the whole joke at thumbnail size.
"""

import os
from pathlib import Path

MAX_BYTES = 1_048_576


def output_dir() -> Path:
    """Pick the grader output folder, falling back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    here = Path(__file__).resolve().parent
    data = (here / "cat.png").read_bytes()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "cat.png is not a PNG"
    assert len(data) <= MAX_BYTES, len(data)
    assert len(data) > 10_000, "image looks like a placeholder"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
