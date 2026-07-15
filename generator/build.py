#!/usr/bin/env python3
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

STEPS = [
    ["generator/validate_svg.py"],
    ["scripts/export_icons.py"],
    ["generator/preview_builder.py"],
    ["generator/manifest_builder.py"],
]

def main() -> None:
    for args in STEPS:
        command = [sys.executable, str(ROOT / args[0])]
        print(f"\n[RUN] {' '.join(command)}")
        subprocess.run(command, cwd=ROOT, check=True)

    print("\n[OK] ORBITAL SIGNAL build completed.")

if __name__ == "__main__":
    main()
