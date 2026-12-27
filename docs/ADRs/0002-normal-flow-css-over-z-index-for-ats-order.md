# ADR 0002: Normal-Flow CSS Gradients over `z-index` for ATS Order

- **Status:** Accepted
- **Date:** 2026-12-28

## Context

Using `position: relative` and `z-index` to overlap the black `EXPERIENCE` tab onto the gray background band caused Chromium to paint non-positioned sections (`PROJECTS`, `SKILLS`, `EDUCATION`) earlier in the PDF content stream than `EXPERIENCE`, failing ATS order verification in PyMuPDF.

## Decision

Remove `z-index` and negative margins on all section containers in `templates/resume-styled.html`. Render the overlapping band header and vertical timeline spine purely via CSS `linear-gradient` backgrounds in normal document flow.

## Consequences

- Visually identical overhanging tab and timeline design.
- Strict top-to-bottom DOM order in **both** PyMuPDF and `pdfplumber`.
- Future layout edits must preserve this invariant (documented in `AGENTS.md` and enforced by CI).
