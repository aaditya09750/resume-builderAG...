# Contributing

This is a personal resume build repository. Corrections, layout suggestions, or ATS parsing bug reports are welcome via issues or pull requests.

## Workflow

1. Edit source templates inside `templates/` (never edit generated PDFs directly).
2. Keep resume content inside the **450–500 word** target for one A4 page.
3. Run the build and verification suite before opening a PR:

```bash
python scripts/build_pdfs.py
```

4. Confirm `OVERALL: PASS` (1 page, named embedded fonts, 10/10 hyperlinks, `PASS` on both PyMuPDF and `pdfplumber` ATS order checks).
5. Use [Conventional Commits](https://www.conventionalcommits.org/) (`feat(templates): ...`, `fix(layout): ...`, `docs(adr): ...`, `chore(repo): ...`).
6. Do **not** commit generated PDFs (`output/*.pdf`) or preview PNGs (`assets/previews/*.png`).
