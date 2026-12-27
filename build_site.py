#!/usr/bin/env python3
"""Assemble the static pages from the page source fragments and the shared layout.

Usage (from the project root):
    python build_site.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

NAV = [
    ("index.html", "Front Page", "index", ""),
    ("latest.html", "The Latest", "latest", ""),
    ("ledger.html", "Cost Ledger", "ledger", " site-nav__link--hot"),
    ("evidence.html", "Claims vs Evidence", "evidence", ""),
    ("buildup.html", "The Buildup", "buildup", ""),
    ("sources.html", "Sources & Methods", "sources", ""),
]


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def render_nav(active_key: str) -> str:
    links = []
    for href, label, key, extra in NAV:
        current = ' aria-current="page"' if key == active_key else ""
        links.append(
            f'        <a class="site-nav__link{extra}" href="{href}"{current}>{label}</a>'
        )
    return (
        '  <nav class="site-nav" aria-label="Primary">\n'
        '    <div class="container site-nav__inner">\n'
        + "\n".join(links)
        + "\n    </div>\n  </nav>"
    )


def build() -> None:
    site = json.loads(read_text(ROOT / "site.json"))
    layout = read_text(ROOT / "_layout.html")

    # The cost model is available both as JSON (for inspection) and as a plain
    # script (so the interactive ledger works when the site is opened locally).
    model = json.loads(read_text(ROOT / "cost-model.json"))
    model_js = (
        "/* Generated from cost-model.json by build_site.py. */\n"
        "window.COST_MODEL = "
        + json.dumps(model, ensure_ascii=False, indent=2)
        + ";\n"
    )
    (ROOT / "cost-model.js").write_text(model_js, encoding="utf-8", newline="\n")

    for key, meta in site["pages"].items():
        fragment = ROOT / meta["source"]
        if not fragment.exists():
            print(f"skip (not yet written): {fragment.name}")
            continue
        content = read_text(fragment).strip("\n")
        scripts = ""
        if key == "ledger":
            scripts = '  <script src="cost-model.js" defer></script>\n  <script src="ledger.js" defer></script>\n'
        tokens = {
            "title": meta["title"],
            "description": meta["description"],
            "page": key,
            "nav": render_nav(key),
            "content": content,
            "scripts": scripts,
            "edition": site["edition"],
            "snapshot_human": site["snapshot_human"],
            "snapshot_long": site["snapshot_long"],
            "tagline": site["tagline"],
        }
        page = layout
        # The content goes in last so that literal double braces inside an
        # article can never be mistaken for a layout token.
        for token in ("title", "description", "page", "nav", "scripts", "edition", "snapshot_human", "snapshot_long", "tagline"):
            page = page.replace("{{" + token + "}}", str(tokens[token]))
        page = page.replace("{{content}}", content)
        out = ROOT / meta["file"]
        out.write_text(page, encoding="utf-8", newline="\n")
        print(f"built {out.name} ({len(page):,} chars)")


if __name__ == "__main__":
    build()
