#!/usr/bin/env python3
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TOKENS_PATH = ROOT / "design" / "tokens" / "tokens.json"
ICON_DIR = ROOT / "source" / "icons"

HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")

def fail(message: str) -> None:
    print(f"[FAIL] {message}")
    raise SystemExit(1)

def main() -> None:
    if not TOKENS_PATH.exists():
        fail(f"Missing tokens file: {TOKENS_PATH}")

    tokens = json.loads(TOKENS_PATH.read_text(encoding="utf-8"))
    allowed_colors = set(tokens["palette"].values())
    expected_viewbox = f"0 0 {tokens['canvas']} {tokens['canvas']}"

    if not ICON_DIR.exists():
        fail(f"Missing icon directory: {ICON_DIR}")

    icons = sorted(ICON_DIR.glob("*.svg"))
    if not icons:
        fail("No SVG icons found.")

    errors: list[str] = []

    for icon in icons:
        try:
            tree = ET.parse(icon)
            root = tree.getroot()
        except ET.ParseError as exc:
            errors.append(f"{icon.name}: invalid XML ({exc})")
            continue

        if root.attrib.get("viewBox") != expected_viewbox:
            errors.append(f"{icon.name}: viewBox must be '{expected_viewbox}'")

        raw = icon.read_text(encoding="utf-8")
        colors = set(re.findall(r"#[0-9A-Fa-f]{6}", raw))
        invalid_colors = colors - allowed_colors
        if invalid_colors:
            errors.append(f"{icon.name}: unsupported colors {sorted(invalid_colors)}")

        stroke_widths = re.findall(r'stroke-width="([^"]+)"', raw)
        for width in stroke_widths:
            try:
                numeric = float(width)
            except ValueError:
                errors.append(f"{icon.name}: invalid stroke width '{width}'")
                continue
            if numeric != float(tokens["stroke"]):
                errors.append(
                    f"{icon.name}: stroke-width {numeric:g}, expected {tokens['stroke']}"
                )

        if "signal" not in raw.lower() and tokens["palette"]["green"] not in raw \
           and tokens["palette"]["blue"] not in raw \
           and tokens["palette"]["yellow"] not in raw \
           and tokens["palette"]["red"] not in raw:
            errors.append(f"{icon.name}: missing visible Signal Node/accent")

    if errors:
        print("\n".join(f"[FAIL] {item}" for item in errors))
        raise SystemExit(1)

    print(f"[OK] Validated {len(icons)} SVG icons.")

if __name__ == "__main__":
    main()
