## Summary
<!-- Briefly describe what changed and why. -->

## Type of Change
- [ ] Template content / wording (`templates/`)
- [ ] Visual layout / typography (`templates/`, `assets/fonts/`)
- [ ] Build / verification script (`scripts/`)
- [ ] Documentation / ADRs (`docs/`, `*.md`)
- [ ] CI / repo configuration (`.github/`, root config)

## Verification Checklist
- [ ] `python -m py_compile scripts/build_pdfs.py scripts/convert_otf_to_ttf.py` passes
- [ ] `python scripts/build_pdfs.py` reports `OVERALL: PASS`
- [ ] Both PDFs remain strictly 1 A4 page with 11/11 valid hyperlinks
- [ ] Visually inspected updated PNG previews in `assets/previews/`
- [ ] No generated PDFs or preview PNGs staged in git
