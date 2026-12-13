"""Add BreadcrumbList structured data to English articles (rewritten each run).

Home -> Articles -> this guide, using the article's own headline.
"""
import json
import re

from pages import root, BASE

START, END = "<!-- breadcrumb:start -->", "<!-- breadcrumb:end -->"

changed = 0
for p in sorted((root / "articles").glob("*.html")):
    s = p.read_text(encoding="utf-8")
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    m = re.search(r'"@type": "Article".*?"headline": "(.*?)"', s)
    if not m or "</head>" not in s:
        continue
    headline = json.loads(f'"{m.group(1)}"')
    url = f"{BASE}articles/{p.name}"
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Flightlog Japan", "item": BASE},
                {"@type": "ListItem", "position": 2, "name": "Articles", "item": BASE},
                {"@type": "ListItem", "position": 3, "name": headline, "item": url}]}
    tag = (f"{START}\n"
           f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>\n'
           f"{END}\n")
    s = s.replace("</head>", tag + "</head>", 1)
    if s != p.read_text(encoding="utf-8"):
        p.write_text(s, encoding="utf-8")
        changed += 1
print(f"breadcrumb: {changed} pages updated")
