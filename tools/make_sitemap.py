#!/usr/bin/env python3
"""Writes sitemap.xml from the pages themselves: every index.html without noindex, with the hreflang
alternates each page declares. Run it last, after the other make_*.py.

    python3 tools/make_sitemap.py
"""

from __future__ import annotations

import datetime
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP = {"pitchbook", "b", "tools", ".git"}


def lastmod(path: Path) -> str:
    """The last commit that touched the page, or today for a page not yet committed."""
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    status = subprocess.run(["git", "status", "--porcelain", "--", str(path)], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return datetime.date.today().isoformat() if status or not out else out


def main():
    entries = []
    for page in sorted(ROOT.rglob("index.html")):
        rel = page.relative_to(ROOT)
        if rel.parts[0] in SKIP:
            continue
        html = page.read_text()
        if 'name="robots" content="noindex"' in html:
            continue
        canonical = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        if not canonical:
            continue
        alts = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', html)
        url = canonical.group(1)
        depth = url.count("/") - 3
        priority = "1.0" if depth == 0 else "0.8" if depth == 1 else "0.6"
        links = "".join(f'\n<xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>' for h, u in alts)
        entries.append(f"<url>\n<loc>{url}</loc>\n<lastmod>{lastmod(rel)}</lastmod>\n<priority>{priority}</priority>{links}\n</url>")
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(entries) + "\n</urlset>\n")
    print(f"Sitemap: {len(entries)} pages.")


if __name__ == "__main__":
    main()
