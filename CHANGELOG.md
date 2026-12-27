# Changelog

All notable changes to this repository follow [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Conventional Commits](https://www.conventionalcommits.org/).

## [1.3.0] - 2026-12-28

### Added
- Portfolio link (`https://aadityag975pf.vercel.app/`) in a balanced 2-line header across both templates (11 verified hyperlinks total).
- Accurate 3–4 word subtitles on project title lines (`ML & GenAI Health Platform`, `Customer Support Ticket CRM`, `Agri-Commerce & ML Crop Platform`).
- `CI/CD` and `Playwright` keywords in `Data & Cloud` skills row.

### Changed
- Reworded `Summary` to lead with 1+ year of production experience while keeping `Expected May 2027` transparently in `Education`.
- Expanded `scripts/build_pdfs.py` to verify all 11 hyperlinks and project subtitle order.

## [1.2.0] - 2026-12-28

### Added
- Standard project layout (`templates/`, `assets/fonts/`, `scripts/`, `output/`, `docs/ADRs/`, `.github/`).
- Standalone `scripts/convert_otf_to_ttf.py` converter for reproducible CFF `.otf` → TrueType `.ttf` conversion.
- Complete documentation suite (`ARCHITECTURE.md`, `AGENTS.md`, `docs/README.md`, `docs/SETUP.md`, `docs/DESIGN_SYSTEM.md`, `docs/CONTENT_GUIDE.md`, and ADRs `0001`–`0004`).
- GitHub issue/PR templates and CI verification workflow (`.github/workflows/ci.yml`).
- Root governance and hygiene files (`.editorconfig`, `.gitattributes`, `.gitignore`, `requirements.txt`, `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`).

### Changed
- Refactored `scripts/build_pdfs.py` to use dynamic `ROOT` paths and `argparse` flags (`--target`, `--out-dir`, `--preview-dir`, `--no-previews`, `--verify-only`).
- Updated `templates/resume-styled.html` `@font-face` path to `../assets/fonts/Telegraf-UltraBold.ttf`.

## [1.1.0] - 2026-12-28

### Fixed
- Replaced `Space Grotesk` with converted TrueType `Telegraf-UltraBold.ttf` (`font-synthesis: none`) matching original Canva typography without unnamed font descriptors.
- Updated CSS tokens to exact Canva swatches (`#0B0A0A` black, `#D3D2D2`-derived `#EAE9E9` bars and `#F0F0F0` band, `#FDFDFD` background).
- Adjusted contact row font size to `7.45pt` for clean space-separated extraction in `pdfplumber`.
- Removed `z-index` stacking contexts that previously reordered `EXPERIENCE` after `EDUCATION` in Chromium's PDF text stream.

## [1.0.0] - 2026-12-28

### Added
- Initial experience-first 1-page HTML templates (`styled` and `plain` ATS fallback) trimmed to ~490 words with zero client names in Experience.
- Automated Playwright PDF build and PyMuPDF/`pdfplumber` verification script.
