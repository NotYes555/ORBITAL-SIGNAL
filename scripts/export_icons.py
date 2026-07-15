#!/usr/bin/env python3
from pathlib import Path
import argparse
import cairosvg

SIZES = [24, 32, 48, 72, 96, 144, 192, 256]

def export_svg(svg_path: Path, out_root: Path) -> None:
    for size in SIZES:
        out_dir = out_root / str(size)
        out_dir.mkdir(parents=True, exist_ok=True)
        cairosvg.svg2png(
            url=str(svg_path),
            write_to=str(out_dir / f"{svg_path.stem}.png"),
            output_width=size,
            output_height=size,
        )

def main():
    parser = argparse.ArgumentParser(description="Export ORBITAL SIGNAL SVG icons to PNG.")
    parser.add_argument("--input", default="source/icons", help="Folder containing SVG icons")
    parser.add_argument("--output", default="dist/png", help="Output folder")
    args = parser.parse_args()

    input_dir = Path(args.input)
    output_dir = Path(args.output)

    svg_files = sorted(input_dir.glob("*.svg"))
    if not svg_files:
        raise SystemExit(f"No SVG files found in {input_dir}")

    for svg in svg_files:
        export_svg(svg, output_dir)
        print(f"Exported: {svg.name}")

if __name__ == "__main__":
    main()
