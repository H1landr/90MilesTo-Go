#!/usr/bin/env python3
"""Validate the built static site using only the Python standard library.

Usage (from the project root):
    python validate_site.py

Checks built pages, internal links/fragments, IDs, citations, images, ARIA references,
and the downloadable cost model. It does not make network requests.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
REQUIRED_PAGES = ["index.html", "latest.html", "ledger.html", "evidence.html", "buildup.html", "sources.html"]
ARCHIVE_PAGE = "dec-27-edition.html"
REQUIRED_ASSETS = [
    "styles.css",
    "pages.css",
    "site.js",
    "ledger.js",
    "cost-model.json",
    "cost-model.js",
    "havana.webp",
    "havana-960.webp",
    "tanker.webp",
    "tanker-960.webp",
    "ship.webp",
    "ship-960.webp",
    "guantanamo.webp",
    "guantanamo-960.webp",
    "cuba-pressure-map.svg",
    "cuba-pressure-map.png",
    "favicon.svg",
]


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.links: list[dict[str, str]] = []
        self.images: list[dict[str, str]] = []
        self.arrays: list[tuple[str, str, list[str]]] = []
        self.scripts: list[str] = []
        self.styles: list[str] = []
        self.bad_cites: list[str] = []
        self.titles: list[str] = []
        self.h1s: list[str] = []
        self.has_description = False
        self.has_viewport = False
        self.lang = ""
        self._tag: str | None = None
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: (v or "") for k, v in attrs}
        if a.get("id"):
            self.ids.append(a["id"])
        if "cite" in a.get("class", "").split() and tag != "a":
            self.bad_cites.append(f"<{tag} class=\"{a.get('class', '')}\">")
        if tag == "a" and "href" in a:
            self.links.append({"href": a["href"], "class": a.get("class", ""), "aria-current": a.get("aria-current", "")})
        if tag == "img":
            self.images.append(a)
        if tag == "meta" and a.get("name") == "description" and a.get("content"):
            self.has_description = True
        if tag == "meta" and a.get("name") == "viewport" and a.get("content"):
            self.has_viewport = True
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "script" and a.get("src"):
            self.scripts.append(a["src"])
        if tag == "link" and a.get("rel") == "stylesheet" and a.get("href"):
            self.styles.append(a["href"])
        for attr in ("aria-labelledby", "aria-describedby", "aria-controls"):
            if a.get(attr):
                self.arrays.append((tag, attr, a[attr].split()))
        if tag in ("title", "h1"):
            self._tag = tag
            self._buf = []

    def handle_data(self, data: str) -> None:
        if self._tag in ("title", "h1"):
            self._buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if self._tag == tag:
            text = " ".join("".join(self._buf).split())
            (self.titles if tag == "title" else self.h1s).append(text)
            self._tag = None
            self._buf = []


def strip_fragment(href: str) -> tuple[str, str]:
    parts = urlsplit(href)
    return unquote(parts.path), parts.fragment


def main() -> int:
    problems: list[str] = []
    parsed: dict[str, Page] = {}

    for rel in REQUIRED_PAGES + [ARCHIVE_PAGE] + REQUIRED_ASSETS:
        if not (ROOT / rel).is_file():
            problems.append(f"missing required file: {rel}")

    if problems:
        print("\n".join(problems))
        return 1

    for name in REQUIRED_PAGES:
        text = (ROOT / name).read_text(encoding="utf-8")
        page = Page()
        page.feed(text)
        parsed[name] = page

        duplicates = sorted(k for k, v in Counter(page.ids).items() if v > 1)
        if duplicates:
            problems.append(f"{name}: duplicate ids {duplicates}")

        if "{{" in text or "}}" in text:
            problems.append(f"{name}: unresolved template tokens")
        if not page.lang.lower().startswith("en"):
            problems.append(f"{name}: missing/wrong html lang ({page.lang!r})")
        if not page.has_description:
            problems.append(f"{name}: missing meta description")
        if not page.has_viewport:
            problems.append(f"{name}: missing viewport")
        if not page.titles:
            problems.append(f"{name}: missing title")
        if len(page.h1s) != 1:
            problems.append(f"{name}: expected one h1, found {len(page.h1s)}")
        if not any(a.get("aria-current") == "page" for a in page.links):
            problems.append(f"{name}: no aria-current navigation link")
        if page.bad_cites:
            problems.append(f"{name}: citation class used on non-links: {page.bad_cites[:4]}")
        for img in page.images:
            if not img.get("alt"):
                problems.append(f"{name}: image missing alt text: {img.get('src')}")
            src = img.get("src", "")
            if src and not src.startswith("data:image/") and not (ROOT / unquote(urlsplit(src).path)).is_file():
                problems.append(f"{name}: missing image {src}")
            if src and not src.startswith("data:image/"):
                problems.append(f"{name}: image source is not embedded as a data URI: {src}")
        for src in page.scripts + page.styles:
            if not (ROOT / unquote(urlsplit(src).path)).is_file():
                problems.append(f"{name}: missing script/style {src}")

    # Internal links, cross-page fragments, ARIA refs and citations.
    annotations = 0
    source_records: set[str] = set()
    cite_targets: set[str] = set()
    for name, page in parsed.items():
        ids = set(page.ids)
        for tag, attr, refs in page.arrays:
            for ref in refs:
                if ref not in ids:
                    problems.append(f"{name}: {tag}[{attr}] points to missing id {ref!r}")
        for link in page.links:
            href = link["href"]
            if href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:")):
                continue
            target, frag = strip_fragment(href)
            if target == "":
                if frag and frag not in ids:
                    problems.append(f"{name}: missing local fragment #{frag}")
                continue
            target_path = ROOT / target
            if not target_path.exists():
                problems.append(f"{name}: broken internal link {href}")
                continue
            if target.endswith(".html") and frag:
                target_ids = set(parsed[target].ids) if target in parsed else set()
                if frag not in target_ids:
                    problems.append(f"{name}: {href} points to missing id {frag!r}")
            if "cite" in link["class"].split() and target == "sources.html":
                annotations += 1
                cite_targets.add(frag)
        for a_id in page.ids:
            if name == "sources.html" and re.fullmatch(r"s\d+", a_id):
                source_records.add(a_id)

    missing_sources = sorted(cite_targets - source_records, key=lambda s: int(s[1:]))
    for ref in missing_sources:
        problems.append(f"citation points to missing source record: {ref}")
    unused_sources = sorted(source_records - cite_targets, key=lambda s: int(s[1:]))
    if unused_sources:
        problems.append(f"source records never cited from an article: {unused_sources}")

    # The first-edition front page is a frozen archive: it must exist, carry the
    # banner, and be linked from the current front page. It is deliberately not
    # built from site.json, so it is not one of REQUIRED_PAGES for rendering.
    archive_text = (ROOT / ARCHIVE_PAGE).read_text(encoding="utf-8")
    if 'class="archive-strip"' not in archive_text:
        problems.append("archive page lacks the archive banner")
    if 'href="index.html"' not in archive_text:
        problems.append("archive page does not link back to the current front page")
    if 'href="dec-27-edition.html"' not in (ROOT / "index.html").read_text(encoding="utf-8"):
        problems.append("current front page does not link to the Dec. 27 archive")

    # Cost model integrity and consistency with the generated browser script.
    try:
        model = json.loads((ROOT / "cost-model.json").read_text(encoding="utf-8"))
        if len(model.get("scenarios", [])) != 4:
            problems.append("cost model should contain four scenarios")
        for scenario in model.get("scenarios", []):
            for field in ("id", "tab", "short", "rangeDisplay", "horizonDisplay", "summary", "basis", "confidence", "calc"):
                if not scenario.get(field):
                    problems.append(f"cost model scenario {scenario.get('id', '?')} missing {field}")
        for receipt in model.get("receipts", []):
            for field in ("id", "label", "display", "note", "source"):
                if not receipt.get(field):
                    problems.append(f"cost model receipt {receipt.get('id', '?')} missing {field}")
        js = (ROOT / "cost-model.js").read_text(encoding="utf-8")
        if "window.COST_MODEL =" not in js or '"scenarios"' not in js:
            problems.append("cost-model.js is not the generated model")
    except Exception as exc:  # pragma: no cover - simple diagnostic path
        problems.append(f"cost model JSON error: {exc}")

    # A few checks that catch accidental leaks of build-machine paths or leftover placeholders.
    for path in [ROOT / n for n in REQUIRED_PAGES] + [ROOT / "styles.css", ROOT / "pages.css"]:
        text = path.read_text(encoding="utf-8")
        if re.search(r"[A-Za-z]:\\\\Users\\\\", text):
            problems.append(f"local Windows user path leaked in {path.name}")

    if problems:
        print(f"FAIL — {len(problems)} problem(s):")
        for problem in problems:
            print(" -", problem)
        return 1

    print("PASS — static site validation")
    print(f"pages: {len(REQUIRED_PAGES)} | archive: 1 | source records: {len(source_records)} | citation links: {annotations}")
    print(f"scenarios: {len(model['scenarios'])} | receipts in model: {len(model['receipts'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
