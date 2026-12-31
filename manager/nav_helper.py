#!/usr/bin/env python3
"""
Safe nav & config helper for mkdocs.yml.
Reads and writes the `nav:` section of mkdocs.yml without corrupting custom YAML tags
like !!python/name:pymdownx.superfences.fence_code_format.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
import yaml

SITE_ROOT = Path(__file__).resolve().parent.parent
MKDOCS_YML = SITE_ROOT / "mkdocs.yml"
DOCS_DIR = SITE_ROOT / "docs"


class _SafeLoaderKeepUnknown(yaml.SafeLoader):
    pass


def _unknown_tag(loader, tag_suffix, node):
    if isinstance(node, yaml.ScalarNode):
        return f"!{tag_suffix} {loader.construct_scalar(node)}"
    return None


_SafeLoaderKeepUnknown.add_multi_constructor("tag:yaml.org,2002:python/", _unknown_tag)


def load_nav():
    raw = MKDOCS_YML.read_text(encoding="utf-8")
    data = yaml.load(raw, Loader=_SafeLoaderKeepUnknown)
    return data.get("nav", []), {
        "site_name": data.get("site_name", ""),
        "site_url": data.get("site_url", ""),
        "site_description": data.get("site_description", ""),
    }


def save_nav(new_nav):
    raw = MKDOCS_YML.read_text(encoding="utf-8")
    nav_yaml = yaml.safe_dump(
        {"nav": new_nav},
        allow_unicode=True,
        sort_keys=False,
        width=1000,
        indent=2,
    )
    # Replace everything from top-level `nav:` to end of file (nav is last section)
    m = re.search(r"^nav:\s*\n", raw, flags=re.MULTILINE)
    if m:
        updated = raw[: m.start()] + nav_yaml
    else:
        updated = raw.rstrip() + "\n\n" + nav_yaml
    MKDOCS_YML.write_text(updated, encoding="utf-8")


def list_all_docs():
    files = []
    for p in sorted(DOCS_DIR.rglob("*.md")):
        rel = p.relative_to(DOCS_DIR).as_posix()
        stat = p.stat()
        files.append({
            "path": rel,
            "size": stat.st_size,
            "mtime": int(stat.st_mtime * 1000),
        })
    return files


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "get"
    if cmd == "get":
        nav, meta = load_nav()
        print(json.dumps({"nav": nav, "meta": meta, "files": list_all_docs()}, ensure_ascii=False))
    elif cmd == "set_nav":
        payload = json.loads(sys.stdin.read())
        save_nav(payload["nav"])
        print(json.dumps({"ok": True}))
    elif cmd == "transform_md":
        sys.path.insert(0, str(SITE_ROOT / "scripts"))
        from sync_notes import transform_markdown
        payload = json.loads(sys.stdin.read())
        converted = transform_markdown(payload["content"])
        print(json.dumps({"content": converted}, ensure_ascii=False))
    else:
        print(json.dumps({"error": f"Unknown command: {cmd}"}))
        sys.exit(1)


if __name__ == "__main__":
    main()
