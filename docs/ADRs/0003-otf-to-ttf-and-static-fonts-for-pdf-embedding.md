# ADR 0003: TrueType Conversion & Static Google Fonts for PDF Embedding

- **Status:** Accepted
- **Date:** 2026-12-28

## Context

When Chromium embedded either Google Fonts' variable `Inter` font or the CFF OpenType `Telegraf UltraBold 800.otf` directly into PDF, PyMuPDF reported empty `BaseFont` descriptors (`''`) and `pdfplumber` emitted `FontBBox` warnings.

## Decision

1. Convert `Telegraf UltraBold 800.otf` to TrueType (`assets/fonts/Telegraf-UltraBold.ttf`) using `fontTools` + `Cu2QuPen` (`scripts/convert_otf_to_ttf.py`), and set `font-synthesis: none` to prevent faux bolding.
2. Request static Google Font weights (`Poppins:wght@400;500;700`, `Lato:wght@400;700`).
3. Fail the build script if any embedded PDF font descriptor is empty.

## Consequences

- Clean named font subsets (`Telegraf-UltraBold`, `Poppins-*`, `Lato-*`) with zero `FontBBox` warnings.
- Consistent cross-viewer rendering and reliable text extraction.
