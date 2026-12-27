<div id="top"></div>

[Home](../../README.md) › [Docs](../../docs/README.md) › **Fonts**

### Typography Assets (`assets/fonts/`)

![TrueType](https://img.shields.io/badge/Format-TrueType_TTF-0B0A0A?style=for-the-badge)
![Telegraf](https://img.shields.io/badge/Display_Font-Telegraf_UltraBold_800-4A4A4A?style=for-the-badge)

Stores the TrueType display font referenced by [`templates/resume-styled.html`](../../templates/resume-styled.html).

| File | PostScript Name | Weight | Purpose |
| :--- | :--- | :---: | :--- |
| `Telegraf-UltraBold.ttf` | `Telegraf-UltraBold` | `800` | Display name (`29.5pt`) and section headings (`11.8pt`) |

## Why TrueType (`.ttf`) Instead of OpenType (`.otf`)?

Playwright Chromium embeds CFF-based `.otf` fonts without a named `BaseFont` descriptor, triggering `FontBBox` warnings in `pdfplumber` and risking fallback issues in older ATS parsers. Converting `Telegraf UltraBold 800.otf` to TrueType via [`scripts/convert_otf_to_ttf.py`](../../scripts/convert_otf_to_ttf.py) ensures a valid named embedded subset (`AAAAAA+Telegraf-UltraBold`).

```bash
python scripts/convert_otf_to_ttf.py "path/to/Telegraf Bold 700.otf" assets/fonts/Telegraf-Bold.ttf
```

## Weight & Licensing Notes

- Canva's original export used a subsetted `Telegraf-Bold` (`700`) missing glyphs `M` and `Y`. `Telegraf UltraBold 800` is ~2.7% wider and visually matches the original geometry. CSS sets `font-synthesis: none` to prevent faux double-bolding.
- **Licensing:** Verify commercial/redistribution rights for Pangram Pangram's `Telegraf` before publishing this repository publicly or bundling font files for redistribution.
- Body fonts (`Poppins` for styled, `Lato` for plain ATS) load statically from Google Fonts at build time.
