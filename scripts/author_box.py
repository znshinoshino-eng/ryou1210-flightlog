"""Add an author box to every English article (rewritten on every run).

The text mirrors about.html: Ryo works for a Japanese railway company in the
Tokyo area. Placed just before the sources box so it reads as the sign-off.
"""
import re

from pages import root

START, END = "<!-- author-box:start -->", "<!-- author-box:end -->"
BOX = f"""{START}
  <aside class="author-box">
    <p><strong>About the author</strong></p>
    <p>I'm Ryo. I live in the Tokyo area and work for a Japanese railway company, so tickets, transfers and station questions are part of my everyday job. Flightlog Japan is where I write down the answers I give travelers, checked against official sources. <a href="../about.html">More about the site</a></p>
  </aside>
  {END}
"""

changed = 0
for p in sorted((root / "articles").glob("*.html")):
    s = p.read_text(encoding="utf-8")
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    for marker in ("  <!-- sources-box:start -->", "  <!-- related:start -->",
                   '  <a class="back-link"'):
        if marker in s:
            s = s.replace(marker, BOX + marker, 1)
            break
    if s != p.read_text(encoding="utf-8"):
        p.write_text(s, encoding="utf-8")
        changed += 1
print(f"author-box: {changed} pages updated")
