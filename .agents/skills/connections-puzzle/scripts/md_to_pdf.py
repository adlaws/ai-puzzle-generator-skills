#!/usr/bin/env python3
"""Create a printable A4 PDF (8 puzzles per sheet, solutions on the back) from a puzzle Markdown document.

Uses the same document format as md_to_html.py (references/markdown-format.md) and headless Chrome/Chromium.
"""
import argparse
import html
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from md_to_html import parse_puzzle, split_puzzles  # noqa: E402

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "print-sheet.html"
BROWSERS = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"]


def parse_selection(spec, available):
    if not spec:
        return sorted(available)
    chosen = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            lo, hi = (int(x) for x in part.split("-", 1))
            chosen.extend(range(lo, hi + 1))
        elif part:
            chosen.append(int(part))
    missing = [n for n in chosen if n not in available]
    if missing:
        raise ValueError(f"puzzles {missing} not found; available: {sorted(available)}")
    return chosen


def find_browser():
    for name in [os.environ.get("CHROME")] + BROWSERS:
        if name and (path := shutil.which(name) or (name if Path(name).is_file() else None)):
            return path
    return None


def build_html(puzzles, title):
    data = json.dumps(puzzles, ensure_ascii=False).replace("<", "\\u003c")
    page = TEMPLATE.read_text(encoding="utf-8")
    return page.replace("__TITLE__", html.escape(title)).replace("__PUZZLES_JSON__", data)


def print_pdf(browser, html_path, pdf_path):
    cmd = [browser, "--headless", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf-no-header",
           f"--print-to-pdf={pdf_path}", "--virtual-time-budget=5000"]
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        cmd.append("--no-sandbox")
    cmd.append(html_path.resolve().as_uri())
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if result.returncode != 0 or not pdf_path.exists() or pdf_path.stat().st_size == 0:
        raise RuntimeError(f"browser failed to create PDF: {result.stderr.strip()[-500:]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("markdown", type=Path, help="puzzle Markdown document (standalone or collection)")
    ap.add_argument("--puzzles", "-p", help="puzzles to include, e.g. '1-8' or '2,5,9' (default: all, in order)")
    ap.add_argument("--output", "-o", type=Path, help="output PDF path (default: <doc>-print.pdf beside the document)")
    ap.add_argument("--html-only", action="store_true", help="write the print-ready HTML instead of a PDF")
    args = ap.parse_args()

    try:
        sections = split_puzzles(args.markdown.read_text(encoding="utf-8"))
        if not sections:
            raise ValueError("no '# Connections Puzzle N' or '## Puzzle N' heading found")
        numbers = parse_selection(args.puzzles, sections)
        puzzles = [parse_puzzle(sections[n], n) for n in numbers]
        for p, n in zip(puzzles, numbers):
            p["title"] = f"Puzzle {n}"
    except (OSError, ValueError) as exc:
        sys.exit(f"error: {exc}")

    page = build_html(puzzles, f"{args.markdown.stem} (print)")
    suffix = ".html" if args.html_only else ".pdf"
    out = args.output or args.markdown.with_name(f"{args.markdown.stem}-print{suffix}")

    if args.html_only:
        out.write_text(page, encoding="utf-8")
    else:
        browser = find_browser()
        if not browser:
            sys.exit("error: Chrome/Chromium not found (set CHROME=/path/to/browser, or use --html-only and print "
                     "from a browser at A4, no margins, background graphics on)")
        with tempfile.TemporaryDirectory() as tmp:
            html_path = Path(tmp) / "sheet.html"
            html_path.write_text(page, encoding="utf-8")
            try:
                print_pdf(browser, html_path, out.resolve())
            except (OSError, RuntimeError, subprocess.TimeoutExpired) as exc:
                sys.exit(f"error: {exc}")

    sheets = -(-len(puzzles) // 8)
    print(f"{out}  ({len(puzzles)} puzzles, {sheets} sheet(s), {sheets * 2} pages)")


if __name__ == "__main__":
    main()
