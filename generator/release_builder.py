#!/usr/bin/env python3
from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"

def main() -> None:
    DIST.mkdir(exist_ok=True)
    archive_base = DIST / "ORBITAL-SIGNAL-0.2.0"
    archive = shutil.make_archive(
        str(archive_base),
        "zip",
        root_dir=ROOT,
        base_dir=".",
    )
    print(f"[OK] Release archive generated: {archive}")

if __name__ == "__main__":
    main()
