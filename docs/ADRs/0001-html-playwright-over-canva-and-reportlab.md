# ADR 0001: HTML/CSS + Playwright over Canva Patching and ReportLab

- **Status:** Accepted
- **Date:** 2026-12-28

## Context

The original Canva-exported PDF (`Aaditya Gunjal Resume.pdf`) used subsetted fonts (missing glyphs `M` and `Y`) and emitted text out of order (`PROJECTS → CAREER OBJECTIVE → Aaditya Gunjal`) when parsed by PyMuPDF. Patching Canva binaries directly is brittle, and ReportLab requires verbose manual coordinate layout for CSS-like styling.

## Decision

Author resumes in semantic HTML/CSS (`templates/`) and render A4 PDFs via Playwright Chromium (`scripts/build_pdfs.py`), verified automatically with PyMuPDF and `pdfplumber`.

## Consequences

- Clean, diffable source control for resume edits.
- True vector text, native clickable PDF link annotations, and exact CSS design parity with Canva.
- Adds a Chromium binary prerequisite for local builds and CI.
