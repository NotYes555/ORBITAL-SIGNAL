#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ICON_DIR = ROOT / "source" / "icons"
DIST = ROOT / "dist"

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    digest.update(path.read_bytes())
    return digest.hexdigest()

def main() -> None:
    icons = []
    for index, icon in enumerate(sorted(ICON_DIR.glob("*.svg")), start=1):
        icons.append({
            "node": f"NODE-{index:02d}",
            "name": icon.stem,
            "file": str(icon.relative_to(ROOT)).replace("\\", "/"),
            "sha256": sha256(icon),
        })

    manifest = {
        "project": "ORBITAL SIGNAL",
        "version": "0.2.0",
        "build_status": "RECOVERED",
        "icons": icons,
    }

    DIST.mkdir(exist_ok=True)
    output = DIST / "manifest.json"
    output.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[OK] Manifest generated: {output}")

if __name__ == "__main__":
    main()
