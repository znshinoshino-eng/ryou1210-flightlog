"""Fill in og:image / twitter:image on pages that don't have one yet.

seo_tags.py leaves pages with a canonical link untouched, which left the top
pages, about/contact/privacy and the JR Pass calculator without a share image.
Uses the top page hero photo. Idempotent; run by the GitHub Action.
"""
import re

from pages import all_pages, root

HERO = ("https://images.unsplash.com/photo-1619082707981-6c8fafea2e8e"
        "?w=1200&amp;h=630&amp;fit=crop&amp;auto=format&amp;q=75")

changed = 0
for p in all_pages():
    s = p.read_text(encoding="utf-8")
    head = s.split("</head>")[0]
    tags = []
    if 'property="og:image"' not in head:
        tags.append(f'<meta property="og:image" content="{HERO}">')
        if 'name="twitter:image"' not in head:
            tags.append(f'<meta name="twitter:image" content="{HERO}">')
    if tags and "</head>" in s:
        s = s.replace("</head>", "\n".join(tags) + "\n</head>", 1)
        p.write_text(s, encoding="utf-8")
        changed += 1
print(f"og-image: {changed} pages updated")
