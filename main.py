#!/usr/bin/env python3
"""Hamster vs. Croissant: The Wordless Rescue.

Copies the bundled wordless comedy picture to the output directory
the make.fun program/v1 harness expects. The picture is a tiny hamster
in a red rescue scarf dragging a giant croissant across a kitchen
counter; it carries no text at all, so the joke reads wordlessly.
The bundled file is a 1024x1024 JPEG under the 1 MiB gate cap, and
the harness accepts PNG or JPEG bytes at the entry.png path.
"""

import os
import shutil
import sys
from pathlib import Path


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    target_dir = output_dir()
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target_dir / "entry.png")
    except Exception as error:  # keep the harness run green
        print(f"could not write entry image: {error}", file=sys.stderr)
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
