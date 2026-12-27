#!/usr/bin/env python3
"""Convert a CFF-based OpenType (.otf) font to a TrueType (.ttf) font for clean PDF embedding."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont, newTable

COPIED_TABLES = ("head", "hhea", "maxp", "OS/2", "hmtx", "cmap", "name", "post", "GDEF", "GPOS", "GSUB")


def convert_otf_to_ttf(src: Path, dst: Path, max_err: float = 1.0) -> None:
    if not src.is_file():
        raise FileNotFoundError(f"Source font not found: {src}")

    otf = TTFont(str(src))
    if "CFF " not in otf:
        raise ValueError(f"Expected CFF OpenType (.otf) font with 'CFF ' table: {src}")

    glyph_order = otf.getGlyphOrder()
    ttf = TTFont()
    ttf.setGlyphOrder(glyph_order)

    for tag in COPIED_TABLES:
        if tag in otf:
            ttf[tag] = otf[tag]

    glyph_set = otf.getGlyphSet()
    glyf = newTable("glyf")
    glyf.glyphs = {}
    for gname in glyph_order:
        tt_pen = TTGlyphPen(glyph_set)
        cu_pen = Cu2QuPen(tt_pen, max_err=max_err, reverse_direction=True)
        glyph_set[gname].draw(cu_pen)
        glyf.glyphs[gname] = tt_pen.glyph()

    ttf["glyf"] = glyf
    ttf["loca"] = newTable("loca")
    ttf.sfntVersion = "\x00\x01\x00\x00"
    ttf["head"].glyphDataFormat = 0

    ttf["post"].formatType = 2.0
    ttf["post"].extraNames = []
    ttf["post"].mapping = {}
    ttf["post"].glyphOrder = glyph_order

    maxp = ttf["maxp"]
    maxp.tableVersion = 0x00010000
    maxp.maxZones = 1
    maxp.maxTwilightPoints = 0
    maxp.maxStorage = 0
    maxp.maxFunctionDefs = 0
    maxp.maxInstructionDefs = 0
    maxp.maxStackElements = 0
    maxp.maxSizeOfInstructions = 0
    maxp.maxComponentElements = 0
    maxp.maxComponentDepth = 0

    dst.parent.mkdir(parents=True, exist_ok=True)
    ttf.save(str(dst))

    check = TTFont(str(dst))
    ps_name = check["name"].getDebugName(6)
    weight = check["OS/2"].usWeightClass
    print(f"Converted OK -> {dst} ({dst.stat().st_size} bytes | ps={ps_name} | weight={weight} | glyphs={len(check.getGlyphOrder())})")


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert a CFF .otf font to TrueType .ttf.")
    parser.add_argument("src", type=Path, help="Input .otf font path.")
    parser.add_argument("dst", type=Path, help="Output .ttf font path.")
    parser.add_argument("--max-err", type=float, default=1.0, help="Cu2Qu approximation error tolerance (default: 1.0).")
    args = parser.parse_args()
    convert_otf_to_ttf(args.src.resolve(), args.dst.resolve(), max_err=args.max_err)
    return 0


if __name__ == "__main__":
    sys.exit(main())
