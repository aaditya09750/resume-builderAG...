<div id="top"></div>

### Resume Builder — Dual-Output, ATS-Verified A4 Resume Pipeline

[![Python](https://img.shields.io/badge/Python-3.10%2B-0B0A0A?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-1.58.0-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)](https://playwright.dev/python/)
[![PyMuPDF](https://img.shields.io/badge/PyMuPDF-1.27.2-4A4A4A?style=for-the-badge)](https://pymupdf.readthedocs.io/)
[![pdfplumber](https://img.shields.io/badge/pdfplumber-0.11.9-4A4A4A?style=for-the-badge)](https://github.com/jsvine/pdfplumber)
[![A4 Single Page](https://img.shields.io/badge/Output-A4_1--Page_Verified-0B0A0A?style=for-the-badge)](#outputs)

HTML/CSS → Playwright Chromium PDF pipeline producing **two verified 1-page A4 resumes** from clean, editable source templates — matching exact Canva brand typography (`Telegraf` + `Poppins`) while guaranteeing strict top-to-bottom ATS text extraction across both **PyMuPDF** and **pdfplumber**.

---

## Resume Preview

| Styled (`Telegraf` + `Poppins`) | Plain ATS (`Lato`) |
| :---: | :---: |
| <a href="output/Aaditya%20Gunjal%20Resume%20-%20Updated.pdf"><img src="assets/previews/preview_styled.png" alt="Aaditya Gunjal Resume - Styled Preview" width="100%" /></a> | <a href="output/Aaditya%20Gunjal%20Resume%20-%20Plain%20ATS.pdf"><img src="assets/previews/preview_plain.png" alt="Aaditya Gunjal Resume - Plain ATS Preview" width="100%" /></a> |
| **[View / Download Styled PDF](output/Aaditya%20Gunjal%20Resume%20-%20Updated.pdf)** | **[View / Download Plain ATS PDF](output/Aaditya%20Gunjal%20Resume%20-%20Plain%20ATS.pdf)** |

---

## Outputs

| Variant | PDF Output | Template | Typography | Best For |
| :--- | :--- | :--- | :--- | :--- |
| **Styled (`Updated.pdf`)** | [`output/Aaditya Gunjal Resume - Updated.pdf`](output/Aaditya%20Gunjal%20Resume%20-%20Updated.pdf) | [`templates/resume-styled.html`](templates/resume-styled.html) | `Telegraf-UltraBold` + `Poppins` | Direct recruiter emails, startups, referrals, human review |
| **Plain ATS (`Plain ATS.pdf`)** | [`output/Aaditya Gunjal Resume - Plain ATS.pdf`](output/Aaditya%20Gunjal%20Resume%20-%20Plain%20ATS.pdf) | [`templates/resume-plain-ats.html`](templates/resume-plain-ats.html) | `Lato` (static Regular/Bold) | Strict ATS portals (Workday, Taleo, iCIMS, Greenhouse) |

Both outputs share the same ~490–500 word, experience-first content tuned for **Full-Stack, Software Engineer, AI/ML, and Forward Deployed Engineer** roles, with **11 active clickable hyperlinks**.

---

## Quick Start

```bash
# 1. Install pinned Python dependencies
pip install -r requirements.txt

# 2. Install Playwright Chromium binary (once)
python -m playwright install chromium

# 3. Build both PDFs into ./output/ and run full ATS QA checks
python scripts/build_pdfs.py
```

Common CLI options:

```bash
# Build into a custom directory (e.g., workspace root)
python scripts/build_pdfs.py --out-dir "c:\SharedData\Projects"

# Rebuild only one variant
python scripts/build_pdfs.py --target styled

# Verify existing PDFs without re-rendering
python scripts/build_pdfs.py --verify-only --no-previews
```

---

## Automated Verification Gates

Every run of [`scripts/build_pdfs.py`](scripts/build_pdfs.py) fails loudly (exit code `1`) if any check regresses:

- **Single page & zero overflow** (`scrollHeight <= clientHeight` in Chromium, PDF page count == `1`).
- **Named static font embedding** (rejects empty `BaseFont` descriptors from variable or CFF `.otf` fonts).
- **11 / 11 hyperlink URI validation** (phone, email, GitHub, LinkedIn, portfolio, plus Live + GitHub on all 3 projects).
- **Dual-parser ATS reading order** (`SUMMARY → EXPERIENCE → PROJECTS → SKILLS → EDUCATION` in both PyMuPDF and `pdfplumber`).
- **150-DPI visual preview export** to `assets/previews/` for manual inspection.

---

## Repository Structure

```text
resume-builder/
├── .github/                  # Issue/PR templates and CI verification workflow
├── assets/
│   ├── fonts/                # Converted TrueType Telegraf font & licensing notes
│   └── previews/             # Tracked 150-DPI README preview PNGs
├── docs/                     # Documentation hub, setup, design system, content guide & ADRs
├── output/                   # Tracked verified PDF outputs
├── scripts/                  # Playwright builder/verifier & OTF-to-TTF converter
├── templates/                # Editable styled and plain ATS HTML/CSS templates
├── AGENTS.md                 # Guardrails for AI coding agents
├── ARCHITECTURE.md           # Build pipeline, stacking-context & font embedding design
└── requirements.txt          # Pinned Python dependencies
```

---

## Documentation

- [Documentation Hub](docs/README.md)
- [Setup & Troubleshooting Guide](docs/SETUP.md)
- [Architecture Specification](ARCHITECTURE.md)
- [Design System & Canva Tokens](docs/DESIGN_SYSTEM.md)
- [Content & ATS Guide](docs/CONTENT_GUIDE.md)
- [Architecture Decision Records (ADRs)](docs/ADRs/)
- [Changelog](CHANGELOG.md)

---

## Privacy & Font Licensing

Generated PDFs (`output/*.pdf`) and preview PNGs (`assets/previews/*.png`) are tracked intentionally so the latest verified resumes render directly in this README. If you publish this repository publicly, review contact information inside `templates/` and confirm licensing rights for `assets/fonts/Telegraf-UltraBold.ttf` (see [SECURITY.md](SECURITY.md) and [assets/fonts/README.md](assets/fonts/README.md)).

<p align="right"><a href="#top">↑ Back to top</a></p>
