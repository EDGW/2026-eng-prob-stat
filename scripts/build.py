#!/usr/bin/env python3
"""Single-source-of-truth build pipeline for 2026-eng-prob-stat.

Markdown (notes/) -> validation -> figures (SVG + PDF) -> Pandoc/Lua -> XeLaTeX PDF.
Uses Python standard library only so it runs anywhere without extra setup.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK_YML = ROOT / "book.yml"
BUILD_DIR = ROOT / "build"
FIG_SCRIPTS_DIR = ROOT / "figures/scripts"
FIG_SVG_DIR = ROOT / "notes/figures"
FIG_PDF_DIR = ROOT / "figures/pdf"
TEMPLATE_TEX = ROOT / "latex/template.tex"
LUA_FILTER = ROOT / "scripts/prob-filter.lua"


def parse_book_yml(path: Path) -> dict:
    """Parse simple key-value & list book.yml without external dependencies."""
    data: dict = {}
    current_list_key: str | None = None
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if line.startswith("  - ") or line.startswith("- "):
            if current_list_key is None:
                raise ValueError(f"List item without key in {path}: {line}")
            item = line.split("- ", 1)[1].strip().strip('"').strip("'")
            data[current_list_key].append(item)
            continue
        if ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val == "":
                data[key] = []
                current_list_key = key
            else:
                current_list_key = None
                if val.lower() == "true":
                    data[key] = True
                elif val.lower() == "false":
                    data[key] = False
                else:
                    data[key] = val.strip('"').strip("'")
    return data


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            return text[end + 5 :]
    return text


def strip_web_only(text: str) -> str:
    text = re.sub(
        r"<!--\s*web-only:start\s*-->.*?<!--\s*web-only:end\s*-->",
        "",
        text,
        flags=re.S,
    )
    # Also strip standalone <Catalog/> just in case
    text = re.sub(r"^\s*<Catalog\s*/?>\s*$", "", text, flags=re.M)
    return text


def check_notes(meta: dict) -> None:
    """Validate Markdown sources before building."""
    errors: list[str] = []
    files = [meta["preface"], *meta["chapters"]]

    if meta.get("watermark"):
        wm = ROOT / meta["watermark_image"]
        if not wm.exists():
            errors.append(f"Missing watermark image: {wm}")

    for rel in files:
        p = ROOT / rel
        if not p.exists():
            errors.append(f"Missing source file listed in book.yml: {rel}")
            continue
        text = strip_frontmatter(p.read_text(encoding="utf-8"))
        lines = text.splitlines()

        # 1. Check container balance (::: important / ::: info / :::)
        depth = 0
        for idx, line in enumerate(lines, 1):
            stripped = line.strip()
            if re.match(r"^:::\s*(important|info)\b", stripped):
                depth += 1
            elif stripped == ":::":
                depth -= 1
                if depth < 0:
                    errors.append(f"{rel}:{idx}: unmatched closing ':::'")
                    depth = 0
        if depth != 0:
            errors.append(f"{rel}: unclosed ':::' container(s) (remaining={depth})")

        # 2. Check display math blocks for blank lines or bare \\ outside environments
        for m in re.finditer(r"\$\$(.*?)\$\$", text, flags=re.S):
            block = m.group(1)
            start_line = text[: m.start()].count("\n") + 1
            # Remove leading blockquote '> ' prefixes for inspection
            cleaned_lines = [re.sub(r"^>\s?", "", l) for l in block.splitlines()]
            for offset, cl in enumerate(cleaned_lines):
                if offset > 0 and offset < len(cleaned_lines) - 1 and cl.strip() == "":
                    errors.append(
                        f"{rel}:{start_line + offset}: blank line inside $$...$$ display math"
                    )
            cleaned_block = "\n".join(cleaned_lines)
            if r"\\" in cleaned_block and r"\begin{" not in cleaned_block:
                errors.append(
                    f"{rel}:{start_line}: bare '\\\\' inside $$...$$ without aligned/gathered/cases"
                )

        # 3. Check image references exist
        for m in re.finditer(r"!\[[^\]]*\]\(([^)]+)\)", text):
            img_rel = m.group(1).strip()
            if img_rel.startswith(("http://", "https://")):
                continue
            img_path = (p.parent / img_rel).resolve()
            if not img_path.exists():
                line_no = text[: m.start()].count("\n") + 1
                errors.append(f"{rel}:{line_no}: missing image '{img_rel}'")

    if errors:
        print("Markdown validation failed:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)
    print(f"[check] OK ({len(files)} markdown files validated)")


def run_cmd(cmd: list[str], cwd: Path = ROOT) -> None:
    print(f"[run] {' '.join(cmd)}")
    subprocess.run(cmd, cwd=cwd, check=True)


def convert_svg_to_pdf(svg: Path, pdf: Path) -> None:
    pdf.parent.mkdir(parents=True, exist_ok=True)
    if shutil.which("rsvg-convert"):
        run_cmd(["rsvg-convert", "-f", "pdf", "-o", str(pdf), str(svg)])
        return
    if shutil.which("inkscape"):
        run_cmd(["inkscape", str(svg), "--export-type=pdf", f"--export-filename={pdf}"])
        return
    if shutil.which("uv"):
        code = (
            "import ctypes.util, pathlib, sys\n"
            "_orig = ctypes.util.find_library\n"
            "def _find(name):\n"
            "    res = _orig(name)\n"
            "    if res: return res\n"
            "    for d in ('/opt/homebrew/lib', '/usr/local/lib'):\n"
            "        cand = pathlib.Path(d) / f'lib{name}.dylib'\n"
            "        if cand.exists(): return str(cand)\n"
            "    return None\n"
            "ctypes.util.find_library = _find\n"
            "import cairosvg\n"
            "cairosvg.svg2pdf(url=sys.argv[1], write_to=sys.argv[2])\n"
        )
        run_cmd(["uv", "run", "--with", "cairosvg", "python", "-c", code, str(svg), str(pdf)])
        return
    raise RuntimeError(
        f"Cannot convert {svg.name} to PDF: install rsvg-convert (librsvg), inkscape, or uv+cairosvg."
    )


def build_figures() -> None:
    FIG_PDF_DIR.mkdir(parents=True, exist_ok=True)
    FIG_SVG_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Run all Python plotting scripts (which output both notes/figures/*.svg and figures/pdf/*.pdf)
    runner = ["uv", "run"] if shutil.which("uv") else [sys.executable]
    for script in sorted(FIG_SCRIPTS_DIR.glob("*.py")):
        run_cmd([*runner, str(script)])

    # 2. Convert any remaining static SVGs (e.g. sum-region.svg) to PDF
    for svg in sorted(FIG_SVG_DIR.glob("*.svg")):
        pdf = FIG_PDF_DIR / f"{svg.stem}.pdf"
        if not pdf.exists() or svg.stat().st_mtime > pdf.stat().st_mtime:
            convert_svg_to_pdf(svg, pdf)
    print(f"[figures] OK ({len(list(FIG_PDF_DIR.glob('*.pdf')))} PDF figures ready)")


def preprocess_markdown(text: str, is_preface: bool = False) -> str:
    text = strip_frontmatter(text)
    text = strip_web_only(text)

    if is_preface:
        # Remove manual "0.1 " / "0.2 " numbering since ctexart numbers subsections before section 1 as 0.1 / 0.2
        text = re.sub(r"^(##\s+)0\.\d+\s+", r"\1", text, flags=re.M)

    out_lines: list[str] = []
    for line in text.splitlines():
        m = re.match(r"^:::\s*(important|info)\s*(.*)$", line.strip())
        if m:
            kind = "importantnote" if m.group(1) == "important" else "examplenote"
            title = m.group(2).strip().replace("\\", "\\\\").replace('"', '\\"')
            out_lines.append(f'::: {{.{kind} data-title="{title}"}}')
        else:
            out_lines.append(line)
    return "\n".join(out_lines).strip() + "\n"


def escape_latex_var(s: str) -> str:
    """Escape characters special to LaTeX in template metadata variables."""
    return s.replace("_", r"\_")


def build_tex(meta: dict, watermark: bool) -> Path:
    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    parts = [
        preprocess_markdown((ROOT / meta["preface"]).read_text(encoding="utf-8"), is_preface=True)
    ]
    for rel in meta["chapters"]:
        parts.append(preprocess_markdown((ROOT / rel).read_text(encoding="utf-8"), is_preface=False))

    combined_md = BUILD_DIR / "combined.md"
    combined_md.write_text("\n\n".join(parts), encoding="utf-8")

    tex_out = BUILD_DIR / "notes.tex"
    cmd = [
        "pandoc",
        str(combined_md),
        "--from=markdown+tex_math_dollars+raw_html+pipe_tables+fenced_divs+strikeout-smart",
        "--to=latex",
        f"--template={TEMPLATE_TEX}",
        f"--lua-filter={LUA_FILTER}",
        "--top-level-division=section",
        "-V", f"title={escape_latex_var(meta['title'])}",
        "-V", f"subject={escape_latex_var(meta['subject'])}",
        "-V", f"author={escape_latex_var(meta['author'])}",
        "-V", f"created_date={meta['created_date']}",
        "-V", f"footer_notice={escape_latex_var(meta['footer_notice'])}",
        "-o", str(tex_out),
    ]
    if meta.get("revision_date"):
        cmd.extend(["-V", f"revision_date={meta['revision_date']}"])
    if meta.get("repo_url"):
        cmd.extend(["-V", f"repo_url={meta['repo_url']}"])
    if watermark:
        cmd.extend([
            "-V", "watermark=true",
            "-V", f"watermark_image={meta['watermark_image']}",
            "-V", f"watermark_text={meta['watermark_text']}",
        ])

    run_cmd(cmd)
    print(f"[tex] Generated {tex_out.relative_to(ROOT)}")
    return tex_out


def verify_xelatex_log(log_path: Path) -> None:
    if not log_path.exists():
        return
    missing = [
        line.strip()
        for line in log_path.read_text(encoding="utf-8", errors="replace").splitlines()
        if "Missing character:" in line
    ]
    if missing:
        print("XeLaTeX reported missing glyphs:", file=sys.stderr)
        for m in missing:
            print(f"  - {m}", file=sys.stderr)
        sys.exit(1)


def build_pdf(meta: dict, tex_path: Path, suffix: str = "") -> Path:
    run_cmd([
        "latexmk",
        "-xelatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-outdir={BUILD_DIR}",
        str(tex_path),
    ])
    verify_xelatex_log(BUILD_DIR / "notes.log")

    built_pdf = BUILD_DIR / "notes.pdf"
    pretty_pdf = BUILD_DIR / f"{meta['output_name']}{suffix}.pdf"
    shutil.copy2(built_pdf, pretty_pdf)

    if not suffix and meta.get("release_asset_slug"):
        slug_pdf = BUILD_DIR / meta["release_asset_slug"]
        shutil.copy2(built_pdf, slug_pdf)
        print(f"[pdf] Ready: {pretty_pdf.relative_to(ROOT)} & {slug_pdf.relative_to(ROOT)}")
    else:
        print(f"[pdf] Ready: {pretty_pdf.relative_to(ROOT)}")
    return pretty_pdf


def main() -> None:
    parser = argparse.ArgumentParser(description="Build probability notes PDF from Markdown.")
    parser.add_argument("--check", action="store_true", help="Only validate Markdown sources.")
    parser.add_argument("--figures", action="store_true", help="Only build SVG/PDF figures.")
    parser.add_argument("--tex", action="store_true", help="Build figures and generate build/notes.tex.")
    parser.add_argument("--skip-figures", action="store_true", help="Skip regenerating figures.")
    parser.add_argument("--no-watermark", action="store_true", help="Disable PDF background watermark.")
    args = parser.parse_args()

    meta = parse_book_yml(BOOK_YML)
    if args.check:
        check_notes(meta)
        return

    if not args.skip_figures:
        build_figures()
    if args.figures:
        return

    check_notes(meta)

    use_watermark = bool(meta.get("watermark", True)) and not args.no_watermark
    tex_path = build_tex(meta, watermark=use_watermark)
    if args.tex:
        return

    suffix = " (无水印打印版)" if args.no_watermark else ""
    build_pdf(meta, tex_path, suffix=suffix)


if __name__ == "__main__":
    main()
