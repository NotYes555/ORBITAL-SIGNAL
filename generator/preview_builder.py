#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
from math import ceil

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ICON_DIR = ROOT / "source" / "icons"
DIST = ROOT / "dist"
TOKENS = json.loads((ROOT / "design/tokens/tokens.json").read_text(encoding="utf-8"))

CELL = 320
ICON_SIZE = 208
COLUMNS = 4
PADDING = 40

def render_svg(svg: Path, png: Path) -> None:
    cairosvg.svg2png(
        url=str(svg),
        write_to=str(png),
        output_width=ICON_SIZE,
        output_height=ICON_SIZE,
    )

def main() -> None:
    icons = sorted(ICON_DIR.glob("*.svg"))
    if not icons:
        raise SystemExit("No icons found.")

    temp = DIST / "_preview"
    temp.mkdir(parents=True, exist_ok=True)

    rows = ceil(len(icons) / COLUMNS)
    width = COLUMNS * CELL + PADDING * 2
    height = rows * CELL + PADDING * 2 + 120

    image = Image.new("RGB", (width, height), TOKENS["palette"]["void"])
    draw = ImageDraw.Draw(image)
    font = ImageFont.load_default()

    title = "ORBITAL SIGNAL // ICON GRID"
    draw.text((PADDING, 28), title, fill=TOKENS["palette"]["line"], font=font)
    draw.text(
        (PADDING, 54),
        "RECOVERED INTERFACE BUILD 0.2.0",
        fill=TOKENS["palette"]["muted"],
        font=font,
    )

    for index, icon in enumerate(icons):
        col = index % COLUMNS
        row = index // COLUMNS
        x = PADDING + col * CELL
        y = PADDING + 100 + row * CELL

        png = temp / f"{icon.stem}.png"
        render_svg(icon, png)
        tile = Image.open(png).convert("RGBA")

        draw.rectangle(
            (x, y, x + CELL - 20, y + CELL - 20),
            outline=TOKENS["palette"]["surface"],
            width=2,
        )
        image.alpha_composite(tile, (x + 46, y + 24)) if image.mode == "RGBA" else image.paste(tile, (x + 46, y + 24), tile)
        draw.text(
            (x + 20, y + 250),
            f"NODE-{index+1:02d} // {icon.stem.upper()}",
            fill=TOKENS["palette"]["muted"],
            font=font,
        )

    DIST.mkdir(exist_ok=True)
    out = DIST / "preview.png"
    image.save(out)
    print(f"[OK] Preview generated: {out}")

if __name__ == "__main__":
    main()
