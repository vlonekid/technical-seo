#!/usr/bin/env python3
"""
Basic technical SEO linter for static HTML or server-rendered pages.

Fetches pages with urllib (no JavaScript) and checks title, meta description,
canonical, robots meta, viewport, lang/dir, H1 count, Open Graph, image alt and
JSON-LD presence. For JS-rendered sites, use a headless browser instead.

Usage:
    python seo_lint.py --base http://localhost/vapeland --pages / /shop/ /product/vp-101/
    python seo_lint.py --base https://example.com --pages /,/about/ --json-out seo.json

Exit code 1 when errors are found (warnings do not fail unless --strict).
"""

from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse


class SeoParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self.meta: list[dict[str, str]] = []
        self.links: list[dict[str, str]] = []
        self.headings: list[tuple[int, str]] = []
        self._heading_tag: str | None = None
        self._heading_text: list[str] = []
        self.html_attrs: dict[str, str] = {}
        self.images: list[dict[str, str]] = []
        self.jsonld = 0
        self._in_jsonld = False
        self._jsonld_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.html_attrs = data
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            self.meta.append(data)
        elif tag == "link":
            self.links.append(data)
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._heading_tag = tag
            self._heading_text = []
        elif tag == "img":
            self.images.append(data)
        elif tag == "script" and data.get("type", "").lower() == "application/ld+json":
            self._in_jsonld = True
            self._jsonld_buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        elif tag == self._heading_tag:
            text = " ".join("".join(self._heading_text).split())
            self.headings.append((int(self._heading_tag[1]), text))
            self._heading_tag = None
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            raw = "".join(self._jsonld_buf).strip()
            if raw:
                try:
                    json.loads(raw)
                    self.jsonld += 1
                except json.JSONDecodeError:
                    self.jsonld = max(self.jsonld, 0)
                    self.invalid_jsonld = getattr(self, "invalid_jsonld", 0) + 1

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        if self._heading_tag:
            self._heading_text.append(data)
        if self._in_jsonld:
            self._jsonld_buf.append(data)


def fetch(url: str, timeout: int) -> tuple[int, str, dict[str, str], str]:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "SeoLint/1.0 (+https://example.invalid)",
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Encoding": "gzip",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read()
            if response.headers.get("Content-Encoding", "").lower() == "gzip":
                raw = gzip.decompress(raw)
            charset = response.headers.get_content_charset() or "utf-8"
            return response.status, response.geturl(), dict(response.headers.items()), raw.decode(charset, errors="replace")
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        if exc.headers.get("Content-Encoding", "").lower() == "gzip":
            raw = gzip.decompress(raw)
        charset = exc.headers.get_content_charset() or "utf-8"
        return exc.code, exc.geturl(), dict(exc.headers.items()), raw.decode(charset, errors="replace")


def meta_value(meta: list[dict[str, str]], key: str, value: str) -> str | None:
    for item in meta:
        if item.get(key, "").lower() == value.lower():
            return item.get("content", "")
    return None


def lint_page(base: str, path: str, timeout: int) -> dict:
    url = path if path.startswith(("http://", "https://")) else base.rstrip("/") + "/" + path.lstrip("/")
    result: dict = {"path": path, "url": url, "errors": [], "warnings": []}
    try:
        status, final_url, headers, body = fetch(url, timeout)
    except Exception as exc:
        result["status"] = None
        result["errors"].append(f"fetch failed: {exc}")
        return result

    result["status"] = status
    result["final_url"] = final_url
    if status != 200:
        result["errors"].append(f"non-200 status: {status}")
        return result

    x_robots = next((v for k, v in headers.items() if k.lower() == "x-robots-tag"), "")
    parser = SeoParser()
    try:
        parser.feed(body)
    except Exception as exc:
        result["errors"].append(f"parse failed: {exc}")
        return result

    title = " ".join(parser.title.split())
    description = meta_value(parser.meta, "name", "description") or ""
    robots = meta_value(parser.meta, "name", "robots") or ""
    viewport = meta_value(parser.meta, "name", "viewport") or ""
    canonical = next((l.get("href", "") for l in parser.links if l.get("rel", "").lower() == "canonical"), "")
    h1s = [t for lvl, t in parser.headings if lvl == 1]
    og_title = meta_value(parser.meta, "property", "og:title")
    og_image = meta_value(parser.meta, "property", "og:image")
    missing_alt = [img.get("src", "") for img in parser.images if "alt" not in img]

    result.update({
        "title": title,
        "title_length": len(title),
        "description_length": len(description),
        "canonical": canonical,
        "robots": robots,
        "lang": parser.html_attrs.get("lang", ""),
        "dir": parser.html_attrs.get("dir", ""),
        "viewport": bool(viewport),
        "h1": h1s,
        "h1_count": len(h1s),
        "og_title": bool(og_title),
        "og_image": bool(og_image),
        "images": len(parser.images),
        "missing_alt": len(missing_alt),
        "jsonld": parser.jsonld,
        "invalid_jsonld": getattr(parser, "invalid_jsonld", 0),
    })

    if not title:
        result["errors"].append("missing <title>")
    elif len(title) < 15 or len(title) > 70:
        result["warnings"].append(f"title length {len(title)} (recommended ~50–60)")
    if not description:
        result["warnings"].append("missing meta description")
    elif len(description) < 70 or len(description) > 170:
        result["warnings"].append(f"meta description length {len(description)} (recommended ~140–160)")
    if "noindex" in robots.lower():
        result["warnings"].append("page is noindex")
    if "noindex" in x_robots.lower():
        result["warnings"].append("X-Robots-Tag contains noindex")
    if not canonical:
        result["errors"].append("missing canonical link")
    elif urlparse(canonical).netloc and urlparse(canonical).netloc != urlparse(base).netloc:
        result["warnings"].append(f"canonical points to another host: {canonical}")
    if not parser.html_attrs.get("lang"):
        result["errors"].append("missing lang on <html>")
    if not viewport:
        result["errors"].append("missing viewport meta")
    if len(h1s) == 0:
        result["errors"].append("missing h1")
    elif len(h1s) > 1:
        result["warnings"].append(f"multiple h1 headings: {len(h1s)}")
    if not og_title:
        result["warnings"].append("missing og:title")
    if not og_image:
        result["warnings"].append("missing og:image")
    if missing_alt:
        result["warnings"].append(f"{len(missing_alt)} image(s) without alt attribute")
    if parser.jsonld == 0:
        result["warnings"].append("no JSON-LD structured data found")
    if getattr(parser, "invalid_jsonld", 0):
        result["warnings"].append("invalid JSON-LD block(s)")
    if not parser.html_attrs.get("dir"):
        result["warnings"].append("no dir attribute on <html>")

    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Basic technical SEO linter")
    parser.add_argument("--base", required=True, help="Base site URL, e.g. https://example.com")
    parser.add_argument("--pages", nargs="+", default=["/"], help="Paths or absolute URLs")
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument("--strict", action="store_true", help="Exit 1 on warnings too")
    parser.add_argument("--json-out", help="Write JSON report")
    args = parser.parse_args()

    results = [lint_page(args.base, path, args.timeout) for path in args.pages]

    error_count = 0
    warning_count = 0
    for r in results:
        errors = r.get("errors", [])
        warnings = r.get("warnings", [])
        error_count += len(errors)
        warning_count += len(warnings)
        flag = "FAIL" if errors else "PASS"
        print(f"[{flag}] {r.get('status')}  {r['path']}  title={r.get('title_length', '-')} desc={r.get('description_length', '-')} h1={r.get('h1_count', '-')} jsonld={r.get('jsonld', 0)}")
        for e in errors:
            print(f"    ERROR {e}")
        for w in warnings:
            print(f"    warn  {w}")

    print(f"\n{len(results)} page(s), {error_count} error(s), {warning_count} warning(s).")

    if args.json_out:
        out = Path(args.json_out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"base": args.base, "results": results}, ensure_ascii=False, indent=2), encoding="utf-8")

    if error_count:
        return 1
    if args.strict and warning_count:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
