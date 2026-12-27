#!/usr/bin/env python3
"""Render styled and plain ATS resume PDFs via Playwright and run ATS verification."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import fitz
import pdfplumber
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = ROOT / "templates"
DEFAULT_OUT_DIR = ROOT / "output"
DEFAULT_PREVIEW_DIR = ROOT / "assets" / "previews"

TEMPLATE_MAP: dict[str, tuple[Path, str]] = {
    "styled": (TEMPLATES_DIR / "resume-styled.html", "Aaditya Gunjal Resume - Updated.pdf"),
    "plain": (TEMPLATES_DIR / "resume-plain-ats.html", "Aaditya Gunjal Resume - Plain ATS.pdf"),
}

EXPECTED_ORDER = [
    "AADITYA GUNJAL",
    "SUMMARY",
    "EXPERIENCE",
    "InfoTechBrains CloudTech Pvt. Ltd.",
    "Built PMO pipelines",
    "Metaminds Studio",
    "Built creator, brand, and admin dashboards",
    "SCJ Entertainments Pvt. Ltd.",
    "Built responsive React.js and Tailwind CSS UI components",
    "PROJECTS",
    "Healance AI Orbit",
    "ML & GenAI Health Platform",
    "Trained Random Forest diabetes",
    "Tixora",
    "Customer Support Ticket CRM",
    "Built a containerized support CRM",
    "AgroReach NextGen",
    "Agri-Commerce & ML Crop Platform",
    "Built buyer and farmer portals",
    "SKILLS",
    "EDUCATION",
]

EXPECTED_URIS = {
    "tel:+918433509521",
    "mailto:aadigunjal0975@gmail.com",
    "https://github.com/aaditya09750",
    "https://www.linkedin.com/in/aaditya09750/",
    "https://aadityag975pf.vercel.app",
    "https://healance-ai-orbit.vercel.app",
    "https://github.com/aaditya09750/HealanceAI-Orbit",
    "https://tixora-orcin.vercel.app",
    "https://github.com/aaditya09750/Tixora",
    "https://agroreach-shop.vercel.app",
    "https://github.com/aaditya09750/Agroreach-NextGen",
}


def normalize_uri(uri: str) -> str:
    if uri.startswith("http") and uri != "https://www.linkedin.com/in/aaditya09750/":
        return uri.rstrip("/")
    return uri


def check_order(text: str, markers: list[str]) -> tuple[bool, list[str]]:
    norm = re.sub(r"\s+", " ", text).lower()
    positions: list[int] = []
    missing: list[str] = []
    for marker in markers:
        idx = norm.find(marker.lower())
        if idx == -1:
            missing.append(marker)
        positions.append(idx)
    if missing:
        return False, missing
    ordered = all(positions[i] < positions[i + 1] for i in range(len(positions) - 1))
    return ordered, []


def render_targets(targets: list[tuple[str, Path, Path]]) -> None:
    with sync_playwright() as pw:
        # Disable Linux FreeType grid-snapping so unhinted fonts (Poppins-Bold)
        # do not produce phantom intra-word spaces or line-wrap drift in PDFs.
        browser = pw.chromium.launch(args=["--font-render-hinting=none", "--disable-lcd-text"])
        try:
            page = browser.new_page()
            for tag, html_path, pdf_path in targets:
                if not html_path.is_file():
                    raise FileNotFoundError(f"Template not found: {html_path}")
                pdf_path.parent.mkdir(parents=True, exist_ok=True)
                page.goto(html_path.as_uri(), wait_until="networkidle", timeout=30000)
                info = page.evaluate(
                    """async () => {
                        await document.fonts.ready;
                        const pg = document.querySelector('.page');
                        const overflow = pg ? {scrollH: pg.scrollHeight, clientH: pg.clientHeight} : null;
                        return {
                            fonts: [...document.fonts].filter(f => f.status === 'loaded').map(f => `${f.family}:${f.weight}`),
                            overflow,
                        };
                    }"""
                )
                print(f"[{tag}] Loaded fonts: {sorted(set(info['fonts']))} | overflow: {info['overflow']}")
                if info["overflow"] and info["overflow"]["scrollH"] > info["overflow"]["clientH"]:
                    raise RuntimeError(f"[{tag}] Vertical overflow detected: {info['overflow']}")
                page.pdf(
                    path=str(pdf_path),
                    format="A4",
                    print_background=True,
                    prefer_css_page_size=True,
                    margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                )
                print(f"[{tag}] Wrote -> {pdf_path}")
        finally:
            browser.close()


def verify_targets(
    targets: list[tuple[str, Path, Path]],
    preview_dir: Path | None,
) -> bool:
    all_passed = True
    for tag, _, pdf_path in targets:
        print("\n" + "=" * 65)
        print(f"VERIFY: {pdf_path.name}")
        if not pdf_path.is_file():
            print(f"  FAIL: PDF not found at {pdf_path}")
            all_passed = False
            continue

        with fitz.open(str(pdf_path)) as doc:
            print(f"  Pages: {len(doc)}")
            if len(doc) != 1:
                print(f"  FAIL: {tag} spilled to {len(doc)} pages")
                all_passed = False

            page = doc[0]
            print(f"  Page rect: {page.rect}")

            fonts = sorted({f[3] for f in page.get_fonts(full=True)})
            print(f"  Embedded fonts: {fonts}")
            if not fonts or any(f == "" for f in fonts):
                print("  FAIL: Blank or missing embedded font descriptor")
                all_passed = False

            ys = [b["bbox"][3] for b in page.get_text("dict")["blocks"] if "lines" in b]
            max_y = max(ys) if ys else 0.0
            print(f"  Lowest text baseline y1: {max_y:.1f} / {page.rect.height:.1f} pt ({max_y / page.rect.height * 100:.1f}%)")

            uris = {normalize_uri(lnk["uri"]) for lnk in page.get_links() if lnk.get("uri")}
            missing_uris = sorted(EXPECTED_URIS - uris)
            print(f"  Hyperlinks ({len(uris)}): {f'ALL {len(EXPECTED_URIS)} OK' if not missing_uris else f'MISSING {missing_uris}'}")
            if missing_uris:
                all_passed = False

            fitz_text = page.get_text("text")
            fitz_ok, fitz_missing = check_order(fitz_text, EXPECTED_ORDER)
            print(f"  PyMuPDF ATS order check: {'PASS' if fitz_ok else f'FAIL (missing={fitz_missing})'}")
            if not fitz_ok:
                print("  --- PyMuPDF RAW TEXT DEBUG ---")
                print(fitz_text)
                print("  --- END DEBUG ---")
                all_passed = False

            if preview_dir is not None:
                preview_dir.mkdir(parents=True, exist_ok=True)
                preview_path = preview_dir / f"preview_{tag}.png"
                page.get_pixmap(dpi=150).save(str(preview_path))
                print(f"  Saved preview -> {preview_path}")

        with pdfplumber.open(str(pdf_path)) as pp:
            pl_txt = pp.pages[0].extract_text() or ""
        pl_ok, pl_missing = check_order(pl_txt, EXPECTED_ORDER)
        print(f"  pdfplumber ATS order check: {'PASS' if pl_ok else f'FAIL (missing={pl_missing})'}")
        if not pl_ok:
            all_passed = False

        real_words = [tok for tok in pl_txt.split() if re.search(r"[A-Za-z0-9]", tok)]
        print(f"  pdfplumber extracted real words: {len(real_words)}")
        print(f"  First 140 chars: {pl_txt[:140]!r}")
        print(f"  Last 140 chars: {pl_txt[-140:]!r}")

    print("\nOVERALL:", "PASS" if all_passed else "FAIL")
    return all_passed


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build and verify Aaditya Gunjal resume PDFs.")
    parser.add_argument(
        "--target",
        choices=("styled", "plain", "all"),
        default="all",
        help="Which template(s) to render/verify (default: all).",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=DEFAULT_OUT_DIR,
        help="Output directory for generated PDFs (default: ./output).",
    )
    parser.add_argument(
        "--preview-dir",
        type=Path,
        default=DEFAULT_PREVIEW_DIR,
        help="Directory for 150-DPI PNG verification previews (default: ./assets/previews).",
    )
    parser.add_argument(
        "--no-previews",
        action="store_true",
        help="Skip saving PNG verification previews.",
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Skip rendering and verify existing PDFs in --out-dir.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    tags = ["styled", "plain"] if args.target == "all" else [args.target]
    out_dir = args.out_dir.resolve()
    targets = [(tag, TEMPLATE_MAP[tag][0], out_dir / TEMPLATE_MAP[tag][1]) for tag in tags]

    if not args.verify_only:
        render_targets(targets)

    preview_dir = None if args.no_previews else args.preview_dir.resolve()
    passed = verify_targets(targets, preview_dir)
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
