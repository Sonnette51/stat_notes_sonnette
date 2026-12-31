#!/usr/bin/env python3
"""
Synchronize and normalize Tsinghua Statistics course notes into the MkDocs site.
- Converts Obsidian callouts (> [!TYPE], > [!TYPE]-, > [!TYPE]+) to MkDocs Material admonitions/details.
- Converts Obsidian [[WikiLinks]] to standard relative Markdown links.
- Normalizes display math ($$) spacing for pymdownx.arithmatex + MathJax v3.
- Copies only referenced images for Linear Regression Analysis with gentle Pillow optimization.
"""

from __future__ import annotations

import json
import os
import posixpath
import re
import shutil
import sys
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

try:
    from PIL import Image
except ImportError:
    Image = None  # type: ignore

SITE_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = SITE_ROOT / "docs"
CONFIG_PATH = SITE_ROOT / "manager" / "sources.json"

CALLOUT_TYPE_MAP = {
    "note": "note",
    "abstract": "abstract",
    "summary": "abstract",
    "tldr": "abstract",
    "info": "info",
    "todo": "info",
    "tip": "tip",
    "hint": "tip",
    "important": "important",
    "success": "success",
    "check": "success",
    "done": "success",
    "question": "question",
    "help": "question",
    "faq": "question",
    "warning": "warning",
    "caution": "warning",
    "attention": "warning",
    "failure": "failure",
    "fail": "failure",
    "missing": "failure",
    "danger": "danger",
    "error": "danger",
    "bug": "bug",
    "example": "example",
    "quote": "quote",
    "cite": "quote",
}

CALLOUT_START_RE = re.compile(
    r"^([ \t]*)>[ \t]*\[!([A-Za-z0-9_-]+)\]([+-])?(?:[ \t]+(.*))?$"
)
FENCE_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})")


def _strip_quote_prefix(line: str, indent: str) -> Optional[str]:
    if not line.startswith(indent):
        return None
    rest = line[len(indent):]
    if rest.startswith("> "):
        return rest[2:]
    if rest == ">" or rest.startswith(">\t"):
        return rest[1:].lstrip("\t")
    if rest.startswith(">"):
        return rest[1:]
    return None


def convert_obsidian_callouts(text: str) -> str:
    lines = text.splitlines()
    out: List[str] = []
    i = 0
    in_fence = False
    fence_char = ""
    fence_len = 0

    while i < len(lines):
        line = lines[i]
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            out.append(line)
            i += 1
            continue

        if not in_fence:
            m = CALLOUT_START_RE.match(line)
            if m:
                indent, raw_type, fold, raw_title = m.groups()
                ctype = CALLOUT_TYPE_MAP.get(raw_type.lower(), "note")
                title = (raw_title or "").strip()
                prefix = "!!!"
                if fold == "-":
                    prefix = "???"
                elif fold == "+":
                    prefix = "???+"

                body_lines: List[str] = []
                i += 1
                while i < len(lines):
                    stripped = _strip_quote_prefix(lines[i], indent)
                    if stripped is None:
                        break
                    body_lines.append(stripped)
                    i += 1

                # Trim trailing blank lines inside body
                while body_lines and not body_lines[-1].strip():
                    body_lines.pop()

                # Recursively convert nested callouts inside body
                if body_lines:
                    nested = convert_obsidian_callouts("\n".join(body_lines))
                    body_lines = nested.splitlines()

                # Ensure blank line before admonition if previous line is non-empty
                if out and out[-1].strip():
                    out.append("")

                if title:
                    escaped_title = title.replace("\\", "\\\\").replace('"', '\\"')
                    out.append(f'{indent}{prefix} {ctype} "{escaped_title}"')
                else:
                    out.append(f"{indent}{prefix} {ctype}")

                if not body_lines:
                    out.append(f"{indent}    ")
                else:
                    for bl in body_lines:
                        if bl.strip():
                            out.append(f"{indent}    {bl}")
                        else:
                            out.append("")

                # Ensure blank line after admonition if next line exists and is non-empty
                if i < len(lines) and lines[i].strip():
                    out.append("")
                continue

        out.append(line)
        i += 1

    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def convert_wikilinks(text: str, link_map: Dict[str, str], current_rel_dir: str) -> str:
    """
    Replace [[Target]] or [[Target|Alias]] or [[Target#Anchor|Alias]] outside code blocks.
    link_map maps note stem (e.g. 'Topic1-做题版') to POSIX path relative to docs/ (e.g. '统计推断/做题版/Topic1-做题版.md').
    """
    lines = text.splitlines()
    out: List[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    def repl(match: re.Match) -> str:
        inner = match.group(1).strip()
        if "|" in inner:
            target_part, alias = inner.split("|", 1)
            alias = alias.strip()
        else:
            target_part, alias = inner, ""
        anchor = ""
        if "#" in target_part:
            note_name, anchor = target_part.split("#", 1)
            note_name = note_name.strip()
            anchor = "#" + anchor.strip()
        else:
            note_name = target_part.strip()

        display = alias or note_name
        if note_name in link_map:
            target_posix = link_map[note_name]
            rel = posixpath.relpath(target_posix, current_rel_dir or ".")
            rel_encoded = rel.replace(" ", "%20")
            return f"[{display}]({rel_encoded}{anchor})"
        return f"**{display}**"

    # Split by inline code spans so we don't touch `[[...]]`
    code_split_re = re.compile(r"(`+[^`]*`+)")
    wiki_re = re.compile(r"\[\[([^\[\]]+)\]\]")

    for line in lines:
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue

        parts = code_split_re.split(line)
        for idx in range(0, len(parts), 2):
            parts[idx] = wiki_re.sub(repl, parts[idx])
        out.append("".join(parts))

    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def normalize_math_blocks(text: str) -> str:
    """
    Ensure standalone $$ display math blocks have blank lines around them so pymdownx.arithmatex
    always parses them cleanly, preserving indentation inside admonitions/lists.
    """
    lines = text.splitlines()
    out: List[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    in_math = False

    for idx, line in enumerate(lines):
        fm = FENCE_RE.match(line)
        if fm:
            marker = fm.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len:
                in_fence = False
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue

        stripped = line.strip()
        if stripped == "$$":
            if not in_math:
                # Opening $$
                if out and out[-1].strip() and not out[-1].lstrip().startswith(("!!!", "???")):
                    out.append("")
                out.append(line)
                in_math = True
            else:
                # Closing $$
                out.append(line)
                in_math = False
                if idx + 1 < len(lines) and lines[idx + 1].strip():
                    out.append("")
            continue

        # Single-line $$...$$ display block
        if not in_math and stripped.startswith("$$") and stripped.endswith("$$") and len(stripped) > 4:
            if out and out[-1].strip() and not out[-1].lstrip().startswith(("!!!", "???")):
                out.append("")
            out.append(line)
            if idx + 1 < len(lines) and lines[idx + 1].strip():
                out.append("")
            continue

        out.append(line)

    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


LOCAL_ONLY_LINK_RE = re.compile(r"\[([^\]]+)\]\(\.\./(?:课堂音频与转写|homework)/[^)]+\)")

def transform_markdown(
    text: str,
    link_map: Optional[Dict[str, str]] = None,
    current_rel_dir: str = "",
) -> str:
    text = convert_obsidian_callouts(text)
    if link_map:
        text = convert_wikilinks(text, link_map, current_rel_dir)
    text = LOCAL_ONLY_LINK_RE.sub(r"`\1`", text)
    text = normalize_math_blocks(text)
    return text


def optimize_and_copy_image(src: Path, dst: Path) -> Tuple[int, int]:
    dst.parent.mkdir(parents=True, exist_ok=True)
    orig_size = src.stat().st_size

    # Skip if already synced and newer
    if dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime and dst.stat().st_size > 0:
        return orig_size, dst.stat().st_size

    ext = src.suffix.lower()
    if Image is None or orig_size < 180_000 or ext not in (".png", ".jpg", ".jpeg"):
        shutil.copy2(src, dst)
        return orig_size, dst.stat().st_size

    try:
        with Image.open(src) as im:
            w, h = im.size
            max_w = 1500
            if w > max_w:
                new_h = int(h * max_w / w)
                im = im.resize((max_w, new_h), Image.Resampling.LANCZOS)
            if ext == ".png":
                # Quantize large non-transparent lecture screenshots lightly to 256 adaptive colors if still huge,
                # otherwise lossless optimize=True.
                if orig_size > 350_000:
                    if im.mode in ("RGBA", "LA"):
                        im_q = im.quantize(colors=256, method=Image.Quantize.FASTOCTREE)
                    else:
                        im_q = im.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT)
                    im_q.save(dst, format="PNG", optimize=True)
                else:
                    im.save(dst, format="PNG", optimize=True)
            else:
                im.convert("RGB").save(dst, format="JPEG", quality=84, optimize=True)
        # If optimization somehow made it larger, copy original
        if dst.stat().st_size >= orig_size:
            shutil.copy2(src, dst)
    except Exception:
        shutil.copy2(src, dst)

    return orig_size, dst.stat().st_size


def sync_lra(src_dir: Path) -> dict:
    target_dir = DOCS_DIR / "线性回归分析"
    target_deriv = target_dir / "补充推导"
    target_dir.mkdir(parents=True, exist_ok=True)
    target_deriv.mkdir(parents=True, exist_ok=True)

    referenced_assets: Set[Path] = set()
    img_re = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
    copied_md = 0

    # Sync P01..P14_*_新版.md
    for src_md in sorted(src_dir.glob("P*_新版.md")):
        raw = src_md.read_text(encoding="utf-8")
        # Fix any Obsidian heading-anchor links to derivations if needed
        converted = transform_markdown(raw)
        for m in img_re.finditer(converted):
            p = m.group(1).split(" ")[0]
            if not p.startswith(("http://", "https://")):
                referenced_assets.add(Path(os.path.normpath(p)))
        (target_dir / src_md.name).write_text(converted, encoding="utf-8")
        copied_md += 1

    # Sync 补充推导/P01..P14_推导与查阅.md
    deriv_src = src_dir / "补充推导"
    for src_md in sorted(deriv_src.glob("P*_推导与查阅.md")):
        raw = src_md.read_text(encoding="utf-8")
        converted = transform_markdown(raw)
        for m in img_re.finditer(converted):
            p = m.group(1).split(" ")[0]
            if not p.startswith(("http://", "https://")):
                rel = os.path.normpath(os.path.join("补充推导", p))
                referenced_assets.add(Path(rel))
        (target_deriv / src_md.name).write_text(converted, encoding="utf-8")
        copied_md += 1

    # Copy only referenced assets
    orig_total = 0
    opt_total = 0
    copied_imgs = 0
    expected_dst_files: Set[Path] = set()

    for rel_asset in sorted(referenced_assets):
        src_img = src_dir / rel_asset
        dst_img = target_dir / rel_asset
        if src_img.exists() and src_img.is_file():
            o, n = optimize_and_copy_image(src_img, dst_img)
            orig_total += o
            opt_total += n
            copied_imgs += 1
            expected_dst_files.add(dst_img.resolve())

    # Remove stale unreferenced assets in docs/线性回归分析/assets
    assets_dst_root = target_dir / "assets"
    if assets_dst_root.exists():
        for existing in assets_dst_root.rglob("*"):
            if existing.is_file() and existing.resolve() not in expected_dst_files:
                existing.unlink()

    return {
        "course": "线性回归分析",
        "markdown_files": copied_md,
        "images": copied_imgs,
        "images_orig_mb": round(orig_total / 1024 / 1024, 2),
        "images_opt_mb": round(opt_total / 1024 / 1024, 2),
    }


def sync_stat_inference(src_dir: Path) -> dict:
    target_dir = DOCS_DIR / "统计推断"
    target_prob_dir = target_dir / "做题版"
    target_dir.mkdir(parents=True, exist_ok=True)
    target_prob_dir.mkdir(parents=True, exist_ok=True)

    main_files = [
        "Topic1-统计学基本概念.md",
        "Topic2-数理统计基础.md",
        "Topic3-点估计.md",
        "Topic4-置信区间与置信域.md",
        "Topic5-参数假设检验.md",
        "Topic6-非参数假设检验.md",
        "Topic7-贝叶斯推断.md",
        "线性回归与方差分析补充.md",
        "选读-高维数据与Lasso稀疏回归.md",
    ]

    prob_files = [
        "Topic1-做题版.md",
        "Topic2-做题版.md",
        "Topic3-做题版.md",
        "Topic4-做题版.md",
        "Topic5-做题版.md",
        "Topic6-做题版.md",
        "Topic7-做题版.md",
        "线性回归-做题版.md",
    ]

    final_prob_file = ""

    # Build WikiLink map
    link_map: Dict[str, str] = {}
    for fname in main_files:
        stem = Path(fname).stem
        link_map[stem] = f"统计推断/{fname}"
    for fname in prob_files:
        stem = Path(fname).stem
        link_map[stem] = f"统计推断/做题版/{fname}"
    if final_prob_file and (src_dir / final_prob_file).exists():
        link_map[Path(final_prob_file).stem] = f"统计推断/做题版/{final_prob_file}"

    copied_md = 0
    for fname in main_files:
        p = src_dir / fname
        if p.exists():
            raw = p.read_text(encoding="utf-8")
            converted = transform_markdown(raw, link_map=link_map, current_rel_dir="统计推断")
            (target_dir / fname).write_text(converted, encoding="utf-8")
            copied_md += 1

    for fname in prob_files:
        p = src_dir / "做题版" / fname
        if p.exists():
            raw = p.read_text(encoding="utf-8")
            converted = transform_markdown(raw, link_map=link_map, current_rel_dir="统计推断/做题版")
            (target_prob_dir / fname).write_text(converted, encoding="utf-8")
            copied_md += 1

    if final_prob_file and (src_dir / final_prob_file).exists():
        raw = (src_dir / final_prob_file).read_text(encoding="utf-8")
        converted = transform_markdown(raw, link_map=link_map, current_rel_dir="统计推断/做题版")
        (target_prob_dir / final_prob_file).write_text(converted, encoding="utf-8")
        copied_md += 1

    return {
        "course": "统计推断",
        "markdown_files": copied_md,
    }


def normalize_probability() -> dict:
    target_dir = DOCS_DIR / "初等概率论"
    updated = 0
    for md_file in sorted(target_dir.glob("*.md")):
        if md_file.name == "index.md":
            continue
        raw = md_file.read_text(encoding="utf-8")
        converted = transform_markdown(raw)
        if converted != raw:
            md_file.write_text(converted, encoding="utf-8")
            updated += 1
    return {
        "course": "初等概率论",
        "updated_files": updated,
        "total_files": len(list(target_dir.glob("*.md"))) - 1,
    }


def load_sources() -> dict:
    default = {
        "lra": "/Users/sonnette/Desktop/线性回归分析",
        "stat_inference": "/Users/sonnette/Desktop/统计推断讲义",
    }
    if CONFIG_PATH.exists():
        try:
            data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
            default.update(data)
        except Exception:
            pass
    return default


def main():
    args = set(sys.argv[1:])
    run_all = not args or "all" in args
    sources = load_sources()
    results = []

    if run_all or "lra" in args:
        src = Path(sources["lra"])
        if src.exists():
            results.append(sync_lra(src))
        else:
            results.append({"course": "线性回归分析", "error": f"Source not found: {src}"})

    if run_all or "stat_inference" in args:
        src = Path(sources["stat_inference"])
        if src.exists():
            results.append(sync_stat_inference(src))
        else:
            results.append({"course": "统计推断", "error": f"Source not found: {src}"})

    if run_all or "probability" in args:
        results.append(normalize_probability())

    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
