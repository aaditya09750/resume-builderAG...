# ADR 0004: Dual Styled and Plain ATS Resume Outputs

- **Status:** Accepted
- **Date:** 2026-12-28

## Context

Human recruiters and startups appreciate strong visual hierarchy (matching personal branding), while legacy ATS portals (Workday, Taleo, iCIMS) perform most reliably on minimal single-column white documents without decorative fills or accent bars.

## Decision

Maintain two synchronized HTML templates sharing identical ~490-word content and hyperlinks:
1. `templates/resume-styled.html` → `Updated.pdf` (brand-matched design)
2. `templates/resume-plain-ats.html` → `Plain ATS.pdf` (minimal single-column `Lato`)

## Consequences

- Best-fit PDF for any application channel.
- Content edits must be applied to both templates until a single JSON data layer is warranted (intentionally deferred to keep templates directly editable).
