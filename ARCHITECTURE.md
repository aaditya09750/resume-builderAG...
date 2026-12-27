<div id="top"></div>

[Home](README.md) › [Docs](docs/README.md) › **Architecture**

### Architecture Specification — Resume Builder Pipeline

[![Pipeline](https://img.shields.io/badge/Pipeline-HTML_to_PDF_to_QA-0B0A0A?style=for-the-badge)](#build-pipeline)
[![ATS](https://img.shields.io/badge/ATS_Order-Dual_Parser_Verified-4A4A4A?style=for-the-badge)](#ats-reading-order-invariant)

---

## Build Pipeline

```mermaid
flowchart LR
    T1["templates/resume-styled.html"] --> PW["Playwright Chromium (A4 PDF)"]
    T2["templates/resume-plain-ats.html"] --> PW
    F1["assets/fonts/Telegraf-UltraBold.ttf"] --> PW
    GF["Google Fonts (Static Poppins / Lato)"] --> PW
    PW --> PDF1["output/Aaditya Gunjal Resume - Updated.pdf"]
    PW --> PDF2["output/Aaditya Gunjal Resume - Plain ATS.pdf"]
    PDF1 --> QA["6-Point QA Verifier (PyMuPDF + pdfplumber)"]
    PDF2 --> QA
    QA --> PNG["assets/previews/preview_*.png (150 DPI)"]
    QA --> EXIT["Exit 0 (PASS) / Exit 1 (FAIL)"]
```

## Module Boundaries

| Path | Responsibility |
| :--- | :--- |
| `templates/resume-styled.html` | Brand-matched A4 template (`Telegraf-UltraBold` + `Poppins`, exact Canva palette, highlighted `EXPERIENCE` band). |
| `templates/resume-plain-ats.html` | Ultra-clean white single-column fallback (`Lato` static weights, zero background bands). |
| `assets/fonts/Telegraf-UltraBold.ttf` | TrueType-converted local display font for reliable Chromium PDF embedding. |
| `scripts/convert_otf_to_ttf.py` | Reproducible `fontTools` + `Cu2QuPen` utility converting CFF `.otf` to TrueType `.ttf`. |
| `scripts/build_pdfs.py` | Headless Chromium renderer + automated page-count, overflow, font-descriptor, hyperlink, word-count, and dual-parser reading-order verifier. |

## ATS Reading-Order Invariant

Chromium writes PDF text operators in **CSS painting / stacking-context order**, not raw HTML order. Any `z-index` or overlapping negative-margin stacking context on a section (e.g., `EXPERIENCE`) causes Chromium to emit non-positioned sections (`PROJECTS`, `SKILLS`, `EDUCATION`) *before* `EXPERIENCE` in the PDF stream.

To keep visual overlap while preserving exact DOM order:
- Zero `z-index` or `position: relative` on `.exp-tab-row` and `.exp-band`.
- Overlap is drawn purely via a CSS `linear-gradient` background behind `.exp-tab-row`.
- Vertical timeline spine is drawn via a CSS `linear-gradient` background on `.timeline`.
- Timeline bullets (`.role-dot`) sit inline before each role title with `aria-hidden="true"`.

## Font Embedding Guarantee

- **Why not CFF `.otf`?** Chromium may embed CFF OpenType fonts without a named `BaseFont`, producing `FontBBox` warnings in `pdfplumber`. Converting to `.ttf` produces `AAAAAA+Telegraf-UltraBold`.
- **Why not variable fonts (e.g., Google Fonts `Inter`)?** Same empty `BaseFont` descriptor issue in Chromium PDF output. Use static weights (`Poppins:400;500;700`, `Lato:400;700`).
- **No faux bolding:** `font-synthesis: none` ensures Chromium never double-bolds `Telegraf-UltraBold`.

## Failure Modes & Safeguards

| Failure Mode | Safeguard |
| :--- | :--- |
| Text clipped off Page 1 by `overflow: hidden` | JS check asserts `scrollHeight <= clientHeight` before printing. |
| Content spills to Page 2 | PyMuPDF asserts `len(doc) == 1`. |
| Broken / missing hyperlink | Verifies exact normalized set of 10 `URI` annotations. |
| Squished contact links merging words | `pdfplumber` checks extracted text spacing & word count (~480–488 real words). |
| Missing Google Fonts offline | Waits for `document.fonts.ready` and asserts non-empty embedded font names. |

## Related Records

- [ADR 0001 — HTML + Playwright over Canva & ReportLab](docs/ADRs/0001-html-playwright-over-canva-and-reportlab.md)
- [ADR 0002 — Normal-Flow CSS over `z-index` for ATS Order](docs/ADRs/0002-normal-flow-css-over-z-index-for-ats-order.md)
- [ADR 0003 — OTF-to-TTF & Static Fonts for PDF Embedding](docs/ADRs/0003-otf-to-ttf-and-static-fonts-for-pdf-embedding.md)
- [ADR 0004 — Dual Styled & Plain ATS Outputs](docs/ADRs/0004-dual-styled-and-plain-ats-outputs.md)
