# AGENTS.md — Repository Guardrails

Rules for AI coding agents and automated tools modifying this repository.

## Hard Constraints

1. **Never modify or overwrite** the original Canva export (`../../Aaditya Gunjal Resume.pdf`) or original font archive (`../../telegraf/`).
2. **Never introduce `z-index` or negative margins** on content sections in `templates/resume-styled.html`. Chromium emits PDF text streams in stacking-context order, breaking ATS reading order (`SUMMARY -> EXPERIENCE -> PROJECTS -> SKILLS -> EDUCATION`).
3. **Never use variable fonts** in templates (e.g., `Inter` variable from Google Fonts), as Chromium writes empty `BaseFont` descriptors and triggers `FontBBox` errors in `pdfplumber`. Stick to static `Poppins`, static `Lato`, and converted TrueType `Telegraf-UltraBold.ttf`.
4. **Preserve 1-page A4 fit and 450–500 word budget.** Run `python scripts/build_pdfs.py` after any edit and require `OVERALL: PASS`.
5. **No client/NDA product names** inside Experience bullets, no commit counts, no CGPA unless explicitly requested, and no AI-cliché phrasing (`spearheaded`, `orchestrated`, `leveraged`, `seamless`, `robust`, `cutting-edge`, `passionate`).
6. **Keep tracked `output/*.pdf` and `assets/previews/*.png` in sync** with template changes by running `python scripts/build_pdfs.py` before committing.
7. **Always verify both parsers:** PyMuPDF (`fitz`) and `pdfplumber` must both report `PASS` on section reading order, and all 11 hyperlink URIs must remain valid.

## Quick Verification Commands

```bash
python -m py_compile scripts/build_pdfs.py scripts/convert_otf_to_ttf.py
python scripts/build_pdfs.py
```
