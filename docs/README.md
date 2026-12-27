<div id="top"></div>

[Home](../README.md) › **Docs**

### Resume Builder — Documentation Hub & Reference Index

![Docs](https://img.shields.io/badge/Docs-Master_Index-0B0A0A?style=for-the-badge&logo=readthedocs&logoColor=white)
![Status](https://img.shields.io/badge/Status-ATS_Verified-2EAD33?style=for-the-badge)

Central index for setup instructions, design tokens, content policy, architecture, and decision records.

---

## Directory Map

| Document | Purpose |
| :--- | :--- |
| [ARCHITECTURE.md](../ARCHITECTURE.md) | Build pipeline diagram, ATS stacking-context invariant, font guarantees & safeguards |
| [SETUP.md](SETUP.md) | Environment setup, Playwright installation, CLI flags & troubleshooting |
| [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md) | Exact Canva hex tokens, typography scale, A4 vertical budget & visual rules |
| [CONTENT_GUIDE.md](CONTENT_GUIDE.md) | 450–500 word budget, anonymization rules, hyperlink map & role-tailoring notes |
| [assets/fonts/README.md](../assets/fonts/README.md) | Font provenance, OTF→TTF conversion & licensing notes |
| [AGENTS.md](../AGENTS.md) | Hard guardrails for AI/coding agents editing templates or scripts |

## Architecture Decision Records (`docs/ADRs/`)

| ADR | Decision |
| :--- | :--- |
| [0001](ADRs/0001-html-playwright-over-canva-and-reportlab.md) | HTML/CSS + Playwright over Canva patching & ReportLab |
| [0002](ADRs/0002-normal-flow-css-over-z-index-for-ats-order.md) | Normal-flow CSS gradients instead of `z-index` for strict ATS order |
| [0003](ADRs/0003-otf-to-ttf-and-static-fonts-for-pdf-embedding.md) | TrueType conversion & static Google Fonts for clean PDF embedding |
| [0004](ADRs/0004-dual-styled-and-plain-ats-outputs.md) | Maintain both styled brand PDF and plain single-column ATS PDF |
