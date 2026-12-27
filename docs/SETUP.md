<div id="top"></div>

[Home](../README.md) › [Docs](README.md) › **Setup**

### Setup, Build & Troubleshooting Guide

[![Python](https://img.shields.io/badge/Python-3.10%2B-0B0A0A?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Chromium-Playwright_1.58-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)](https://playwright.dev/python/)

---

## Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Building & Verifying PDFs](#building--verifying-pdfs)
- [Converting Additional Display Fonts](#converting-additional-display-fonts)
- [Troubleshooting](#troubleshooting)

---

## Prerequisites

- **Python 3.10+** (verified on Python 3.14)
- **Internet access during builds** (loads static `Poppins` and `Lato` weights from Google Fonts)

## Installation

```bash
cd resume-builder

# Optional virtual environment
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux:        source .venv/bin/activate

pip install -r requirements.txt
python -m playwright install chromium
```

## Building & Verifying PDFs

```bash
# Default: renders both PDFs into ./output/ and PNG previews into ./assets/previews/
python scripts/build_pdfs.py

# Write final PDFs directly into a custom folder (e.g. parent Projects directory)
python scripts/build_pdfs.py --out-dir "c:\SharedData\Projects"

# Render only the styled or plain ATS variant
python scripts/build_pdfs.py --target styled
python scripts/build_pdfs.py --target plain

# Re-run verification without re-rendering
python scripts/build_pdfs.py --verify-only --no-previews
```

Expected final line: `OVERALL: PASS`.

## Converting Additional Display Fonts

If you acquire `Telegraf-Bold 700.otf` later:

```bash
python scripts/convert_otf_to_ttf.py "path/to/Telegraf Bold 700.otf" assets/fonts/Telegraf-Bold.ttf
```

Update `@font-face` in `templates/resume-styled.html` to point to `../assets/fonts/Telegraf-Bold.ttf` and re-run `python scripts/build_pdfs.py`.

## Troubleshooting

| Issue | Cause | Fix |
| :--- | :--- | :--- |
| `FAIL: Blank or missing embedded font descriptor` | Google Fonts unreachable, variable font used, or CFF `.otf` referenced directly | Check network access, keep static font URLs, and convert `.otf` → `.ttf` via `scripts/convert_otf_to_ttf.py`. |
| `Vertical overflow detected` | Added text exceeded 1 A4 page height in `resume-styled.html` | Trim redundant wording or slightly tighten vertical padding/line-height (keep body ≥ `7.4pt`). |
| `PyMuPDF` or `pdfplumber ATS order check: FAIL` | `z-index` or negative margin created a stacking context reordering text | Remove `z-index`; use normal-flow CSS gradients (see [ADR 0002](ADRs/0002-normal-flow-css-over-z-index-for-ats-order.md)). |
| Contact items merged in `pdfplumber` | Contact line font too large, removing gaps between flex items | Keep `.contact` around `7.45pt` so items stay cleanly separated. |
