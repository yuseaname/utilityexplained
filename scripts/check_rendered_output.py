#!/usr/bin/env python3
"""Fail the build if rendered HTML contains leaked shortcode markup.

SQ-064 lesson (2026-08-30): single-brace `{< ... >}` shortcodes in article
markdown render as literal text on the live site while every content-side
gate (image-path check, content audit) still passes — the files exist and
the text parses. The only reliable detection point is the RENDERED output.
This script greps public/ for the escaped and raw leak signatures and
exits 1 if any are found.

Usage: python3 scripts/check_rendered_output.py [root=public]

Also gates FAQPage JSON-LD content (T-008, 2026-12-19): question names and
answer texts must not carry literal quote characters, and every ld+json block
must parse — see faq_schema_defects().
"""
import json
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "public")

# Escaped form (Hugo/minify renders `{<` as `{&lt;`) and raw fallback.
PATTERNS = [
    re.compile(r"\{&lt;\s*/?\s*(visual|product-box|faq|amazon|affiliate-disclosure|image)"),
    re.compile(r"\{<\s*(visual|product-box)"),
]

# 2026-10-28 attribution gate: every amazon.com URL anywhere in rendered HTML
# (hrefs, JSON-LD citation schema, inline text) must carry tag= — untagged
# ones earn under Associates "Other" with zero per-site attribution.
# Char class includes backslash so JSON-escaped URLs (\u0026tag=...) match fully.
AMZ_URL = re.compile(r"https?://(?:www\.)?amazon\.com/[^\s\"'<>)]*")

# T-008 gate: FAQPage JSON-LD question/answer strings must not carry literal
# quote characters. Cause was html/template JS-context double-encoding —
# `{{ $q | jsonify }}` inside <script> emits the already-quoted JSON string
# with its quotes escaped ("name":"\"How many...?\""): valid JSON, parses, but
# Google sees every Q/A wrapped in quote marks (150 pages, found 2026-11-27).
# Attribute quotes are optional because --minify may drop them.
LD_JSON = re.compile(
    r"<script[^>]*type=[\"']?application/ld\+json[\"']?[^>]*>(.*?)</script>", re.S | re.I
)


def faq_entities(node):
    """Yield the mainEntity list of every FAQPage node, descending lists and @graph."""
    if isinstance(node, list):
        for n in node:
            yield from faq_entities(n)
    elif isinstance(node, dict):
        types = node.get("@type")
        types = types if isinstance(types, list) else [types]
        if "FAQPage" in types and isinstance(node.get("mainEntity"), list):
            yield node["mainEntity"]
        if isinstance(node.get("@graph"), list):
            yield from faq_entities(node["@graph"])


def faq_schema_defects(text, rel):
    """Return defect strings for one rendered page. Unparseable blocks are reported
    too: a parse failure would otherwise hide the quote regression from this gate."""
    bad = []
    for js in LD_JSON.findall(text):
        try:
            data = json.loads(js)
        except ValueError as e:
            bad.append(f"{rel}: unparseable ld+json: {str(e)[:60]}")
            continue
        for entities in faq_entities(data):
            for e in entities:
                if not isinstance(e, dict):
                    continue
                answer = e.get("acceptedAnswer")
                answer = answer if isinstance(answer, dict) else {}
                for label, val in (("name", e.get("name")), ("text", answer.get("text"))):
                    if isinstance(val, str) and len(val) >= 2 and val[0] == '"' and val[-1] == '"':
                        bad.append(f"{rel}: FAQ {label} wrapped in literal quotes: {val[:60]!r}")
    return bad

# T-010 gate (2026-12-31): the embedded site-search index (layouts/_default/search.html)
# has the same html/template JS-context double-encoding T-008 fixed in the FAQ partial —
# bare `{{ .Title | jsonify }}` inside <script type="application/json"> emits the quoted
# JSON string with its quotes escaped, so the client-side index stores literal quote marks
# around every title/description and the search results render as "Furnace Won't Turn On?".
# Opening tag matched loosely: --minify drops attribute quotes and may reorder attributes.
SEARCH_INDEX = re.compile(r"(<script[^>]*>)(.*?)</script>", re.S | re.I)
SEARCH_TAG = re.compile(r"<script[^>]*\bsearch-index\b[^>]*>", re.I)
SEARCH_FIELDS = ("title", "desc", "url", "category")

def search_index_defects(text, rel):
    """Parse #search-index and flag any string field wrapped in literal quotes, plus
    parse failures (same rationale as faq_schema_defects)."""
    bad = []
    for open_tag, js in SEARCH_INDEX.findall(text):
        if not SEARCH_TAG.fullmatch(open_tag.strip()):
            continue
        try:
            data = json.loads(js)
        except ValueError as e:
            bad.append(f"{rel}: unparseable search index: {str(e)[:60]}")
            continue
        if not isinstance(data, list):
            bad.append(f"{rel}: search index is not a JSON array")
            continue
        for i, entry in enumerate(data):
            if not isinstance(entry, dict):
                continue
            for f in SEARCH_FIELDS:
                val = entry.get(f)
                if isinstance(val, str) and len(val) >= 2 and val[0] == '"' and val[-1] == '"':
                    bad.append(f"{rel}: search index entry {i} field '{f}' wrapped in literal quotes: {val[:60]!r}")
    return bad

def main() -> int:
    if not root.is_dir():
        print(f"FAIL — rendered root not found: {root}")
        return 1
    bad = []
    faq_pages = 0
    for page in root.rglob("*.html"):
        text = page.read_text(errors="ignore")
        rel = page.relative_to(root)
        for pat in PATTERNS:
            for m in pat.finditer(text):
                bad.append(f"{rel}: ...{m.group(0)[:50]}...")
        for m in AMZ_URL.finditer(text):
            if "tag=" not in m.group(0):
                bad.append(f"{rel}: untagged amazon URL: {m.group(0)[:90]}")
        if '"FAQPage"' in text:
            faq_pages += 1
        bad.extend(faq_schema_defects(text, rel))
        bad.extend(search_index_defects(text, rel))
    if bad:
        print(f"FAIL — leaked markup / untagged Amazon URLs / FAQ or search-index schema defects at {len(bad)} location(s):")
        for line in bad[:20]:
            print(" ", line)
        return 1
    print(f"OK — no leaked shortcode markup in rendered HTML; FAQPage schema clean on {faq_pages} pages; search index clean.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
