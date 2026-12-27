"""Generate English topic hub pages under guides/ from the cards on index.html.

Each hub groups the guides on one theme (rail passes, airport access, where to
stay, IC cards and tickets, day trips) with the same card titles and excerpts
as the top page, plus a short FAQ. Rewritten on every run, so new cards appear
automatically where a hub uses a slug prefix. Run by the GitHub Action.
"""
import html
import json
import re

from pages import root, BASE

CARD = re.compile(
    r'<a class="post-card[^"]*" href="articles/([a-z0-9-]+)\.html"(?: data-region="[^"]*")?>(.*?)</a>',
    re.S)

HUBS = [
    {
        "slug": "japan-rail-passes",
        "title": "Japan Rail Passes and Shinkansen Tickets: Which Ones Pay Off",
        "desc": "Japan Rail Pass math, regional passes, the JR Pass calculator and shinkansen tickets, checked against official fares by a Japanese railway worker.",
        "intro": [
            "The pass question is the one I hear most at work, and the honest answer is that it depends entirely on where you are actually going. These guides do the arithmetic route by route, so you can see when a pass pays off and when plain tickets are cheaper.",
            "Start with the calculator if you already know your itinerary. Start with the pass comparison if you don't.",
        ],
        "groups": [
            ("Do the math first", ["japan-rail-passes-worth-it", "jr-pass-calculator",
                                   "regional-jr-passes-vs-japan-rail-pass"]),
            ("Regional and city passes", ["kansai-passes-compared", "hakone-freepass-vs-fuji-hakone-pass",
                                          "green-cars-tokyo-local-jr-lines"]),
            ("Shinkansen tickets and seats", ["how-to-buy-shinkansen-tickets-before-you-arrive",
                                              "shinkansen-how-to-ride", "big-suitcase-shinkansen-160cm-rule"]),
            ("Long-distance alternatives", ["tokyo-to-osaka-shinkansen-vs-plane-vs-night-bus",
                                            "night-bus-tokyo-osaka-kyoto"]),
        ],
        "faq": [
            ("Is the Japan Rail Pass worth it?",
             "Only if your long-distance JR fares add up to more than the pass price within its validity window. For a simple Tokyo-Kyoto return it usually does not; for a trip with several shinkansen legs it can. The calculator guide walks through the comparison with your own route."),
            ("Can I buy shinkansen tickets before I arrive in Japan?",
             "Yes, through official channels such as smartEX and JR reservation sites, and the guides here explain which one fits your route and how pickup works at the station."),
            ("Are regional passes better than the nationwide pass?",
             "Often, yes. If most of your travel stays in one region, a regional pass is usually cheaper than the nationwide Japan Rail Pass. The regional comparison guide shows where each one wins."),
        ],
    },
    {
        "slug": "airport-access-japan",
        "title": "Getting From Japan's Airports Into the City: Narita, Haneda and Kansai",
        "desc": "Narita, Haneda and Kansai airport trains and buses compared by price and time, plus late arrivals, airport hotels and arrival procedures.",
        "intro": [
            "The airport train is the first decision of the trip, and the cheapest option is not always the one that gets you to your hotel calmly. These guides compare the real choices from Narita, Haneda and Kansai, including what to do when you land late at night.",
        ],
        "groups": [
            ("Tokyo airports", ["narita-tokyo-tickets-passes", "haneda-tokyo-tickets-passes",
                                "narita-or-haneda-which-airport", "arriving-late-narita-haneda"]),
            ("Kansai airport", ["kansai-airport-to-osaka-kyoto"]),
            ("Arriving and leaving", ["arriving-in-japan-immigration-customs-visit-japan-web",
                                      "tax-free-refund-japan-airport", "narita-haneda-airport-hotels",
                                      "private-car-transfer-chauffeur-tokyo"]),
        ],
        "faq": [
            ("What is the cheapest way from Narita Airport to Tokyo?",
             "The local Keisei and JR trains cost far less than the express trains but take longer and may mean a transfer with luggage. The Narita guide compares every option by fare, time and where in Tokyo it actually drops you."),
            ("Haneda or Narita: which airport is easier?",
             "Haneda is much closer to central Tokyo, so the train ride is short and cheap. Narita has more long-haul flights but a longer, pricier transfer. The comparison guide covers both sides."),
            ("What if my flight lands late at night?",
             "Trains stop running around midnight, so a late arrival can mean a bus, a taxi or an airport hotel. The late-arrival guide lists the last departures and the sensible fallbacks."),
        ],
    },
    {
        "slug": "where-to-stay-japan",
        "title": "Where to Stay in Japan on a First Trip, City by City",
        "desc": "Where to stay in Tokyo, Osaka, Kyoto, Sapporo, Sendai, Nagoya, Hiroshima, Kanazawa and Fukuoka, judged by trains and day trips by a railway worker.",
        "intro": [
            "Where you sleep decides how much of your trip is spent on trains. I judge each area the way I would for my own family: how fast you reach the shinkansen, the airport train and the day trips you actually plan to take, not just how the neighborhood looks in photos.",
        ],
        "groups": [
            ("The big three", ["where-to-stay-tokyo-first-trip", "where-to-stay-osaka-first-trip",
                               "where-to-stay-kyoto-first-trip"]),
            ("More cities", ["where-to-stay-sapporo-first-trip", "where-to-stay-sendai-first-trip",
                             "where-to-stay-nagoya-first-trip", "where-to-stay-hiroshima-first-trip",
                             "where-to-stay-kanazawa-first-trip", "where-to-stay-fukuoka-first-trip"]),
            ("Airport nights", ["narita-haneda-airport-hotels"]),
        ],
        "faq": [
            ("Should I stay near the main station or downtown?",
             "Near the station if you have early shinkansen, airport trains or day trips; downtown if your evenings matter more and your sightseeing is walkable. Each city guide weighs the two with actual train times."),
            ("How many nights do I need in each city?",
             "That depends on your day trips. The guides note which sights are day trips from each base, so you can count nights by what you want to see rather than by guesswork."),
        ],
    },
    {
        "slug": "ic-cards-and-tickets-japan",
        "title": "IC Cards, Ticket Gates and Station Know-How in Japan",
        "desc": "Suica, PASMO and ICOCA, Welcome Suica, contactless cards, big-station navigation, lockers, luggage forwarding and what to do when things go wrong.",
        "intro": [
            "Most visitor trouble at Japanese stations is small and fixable: the wrong gate, a card that will not tap, a transfer that looks impossible on the map. These are the guides I would hand you at the station window.",
        ],
        "groups": [
            ("Cards and payment", ["ic-cards-suica-pasmo-icoca", "welcome-suica-guide",
                                   "contactless-credit-card-trains-japan"]),
            ("Finding your way", ["tokyo-train-network-jr-metro-toei", "finding-your-platform-japan-stations",
                                  "tokyo-station-guide", "shinjuku-station-guide", "kyoto-station-guide",
                                  "tokyo-rush-hour-guide"]),
            ("Luggage", ["coin-lockers-luggage-storage-japan", "luggage-forwarding-japan"]),
            ("When something goes wrong", ["train-delays-japan-refunds", "lost-something-on-train-japan",
                                           "wheelchair-step-free-trains-japan"]),
            ("Other ways around", ["local-buses-in-japan", "taxis-in-japan", "driving-in-japan-visitor-guide"]),
        ],
        "faq": [
            ("Do I need a Suica, or can I tap my credit card?",
             "An IC card works on almost every train and bus in Japan; contactless credit cards work only on some lines. The IC card guide explains the difference and where each one is accepted."),
            ("What is Welcome Suica and how is it different?",
             "Welcome Suica is the visitor version sold at airports and major stations, with no deposit but a fixed validity period. The Welcome Suica guide covers where to buy it and how to use up the balance."),
            ("What should I do if the ticket gate rejects my card?",
             "Do not force your way through. Take the card to the staffed window next to the gates; staff can see what happened and fix it in a minute. The station guides explain the common causes."),
        ],
    },
    {
        "slug": "day-trips-by-train-japan",
        "title": "Day Trips by Train in Japan: From Tokyo, Kyoto and Osaka",
        "desc": "Day trips by train from Tokyo, Kyoto and Osaka: Kamakura, Nikko, Mt Fuji and Hakone, Nara, Himeji, Hiroshima and more, with tickets and timing.",
        "intro": [
            "Japan's trains make day trips easy, but the ticket choice and the last train home decide whether the day feels relaxed or rushed. Each guide below covers the route, the pass or ticket that fits, and how much time you really get there.",
        ],
        "groups": [
            ("From Tokyo", ["kamakura-enoshima-day-trip", "nikko-day-trip-from-tokyo",
                            "mt-fuji-hakone-day-trips-from-tokyo", "matsumoto-day-trip-from-tokyo",
                            "sendai-matsushima-from-tokyo", "snow-monkeys-jigokudani-by-train",
                            "ski-day-trip-gala-yuzawa-shinkansen", "tokyo-disney-resort-by-train",
                            "onsen-towns-by-train-from-tokyo"]),
            ("From Kyoto and Osaka", ["nara-day-trip-from-kyoto-osaka", "himeji-castle-day-trip-from-osaka-kyoto",
                                      "kobe-day-trip-from-osaka-kyoto", "hiroshima-miyajima-day-trip-from-osaka-kyoto",
                                      "koyasan-by-train-from-osaka", "kyoto-osaka-getting-around",
                                      "onsen-towns-by-train-osaka-kyoto", "universal-studios-japan-tickets"]),
            ("Longer rail journeys", ["kyushu-by-rail-fukuoka-yufuin-beppu", "nagasaki-by-kamome-from-fukuoka",
                                       "hokkaido-winter-by-rail", "niseko-by-train-bus-from-sapporo",
                                       "zao-onsen-ski-by-train-from-tokyo", "shirakawa-go-bus-takayama-kanazawa",
                                       "nakasendo-magome-tsumago-walk", "historic-towns-by-jr-kanazawa-takayama-kurashiki-kawagoe",
                                       "scenic-train-rides-japan", "sake-towns-by-train-fushimi-saijo"]),
        ],
        "faq": [
            ("Which day trips from Tokyo are easiest by train?",
             "Kamakura and Enoshima, Nikko, and Mt Fuji or Hakone are the classics, all reachable without a car. Each guide compares the trains and passes so you can pick by time and budget."),
            ("Can I visit Hiroshima and Miyajima as a day trip from Osaka or Kyoto?",
             "Yes, by shinkansen it is a long but very doable day. The Hiroshima guide lays out the timing, including the ferry to Miyajima and the last sensible train back."),
            ("Do I need to reserve seats for day-trip trains?",
             "On limited express and shinkansen legs, reserving is usually worth it, especially on weekends. The individual guides say where a reservation matters and where a plain IC card tap is fine."),
        ],
    },
]


def card_data():
    index = (root / "index.html").read_text(encoding="utf-8")
    data = {}
    for slug, body in CARD.findall(index):
        img = re.search(r'<img class="thumb" src="([^"]+)"', body)
        title = re.search(r'<h2>(.*?)</h2>', body, re.S)
        excerpt = re.search(r'<p class="excerpt">(.*?)</p>', body, re.S)
        cat = re.search(r'<div class="cat">(.*?)</div>', body, re.S)
        clean = lambda m: html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else ""
        page = root / "articles" / f"{slug}.html"
        hero = re.search(r'<img[^>]*\balt="([^"]+)"[^>]*\bwidth="1200"', page.read_text(encoding="utf-8")) if page.exists() else None
        data[slug] = {"img": html.unescape(img.group(1)) if img else "",
                      "alt": html.unescape(hero.group(1)) if hero else "",
                      "title": clean(title), "excerpt": clean(excerpt), "cat": clean(cat)}
    return data


def esc(s):
    return html.escape(s, quote=True)


def build(hub, cards):
    url = f"{BASE}guides/{hub['slug']}.html"
    first = next(s for _, slugs in hub["groups"] for s in slugs if s in cards)
    og_img = cards[first]["img"].replace("w=720&h=405", "w=1200&h=675")
    ld = [
        {"@context": "https://schema.org", "@type": "CollectionPage",
         "name": hub["title"], "description": hub["desc"], "inLanguage": "en",
         "url": url,
         "author": {"@type": "Person", "name": "Ryo", "url": BASE + "about.html"},
         "publisher": {"@type": "Organization", "name": "Flightlog Japan", "url": BASE}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in hub["faq"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Flightlog Japan", "item": BASE},
             {"@type": "ListItem", "position": 2, "name": hub["title"], "item": url}]},
    ]
    ld_html = "\n".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>'
        for x in ld)
    sections = []
    for heading, slugs in hub["groups"]:
        items = []
        for slug in slugs:
            c = cards.get(slug)
            if not c:
                print(f"hubs: WARNING missing card {slug}")
                continue
            items.append(
                f'    <a class="post-card" href="../articles/{slug}.html">\n'
                f'      <img class="thumb" src="{esc(c["img"])}" alt="{esc(c["alt"])}" loading="lazy" width="720" height="405">\n'
                f'      <div class="cat">{esc(c["cat"])}</div>\n'
                f'      <h3>{esc(c["title"])}</h3>\n'
                f'      <p class="excerpt">{esc(c["excerpt"])}</p>\n'
                f'    </a>')
        sections.append(
            f'  <section class="post-section">\n'
            f'    <div class="section-head"><h2>{esc(heading)}</h2></div>\n'
            f'    <div class="post-list">\n' + "\n".join(items) + "\n    </div>\n  </section>")
    faq_html = "\n".join(
        f"    <h3>{esc(q)}</h3>\n    <p>{esc(a)}</p>" for q, a in hub["faq"])
    other_hubs = "\n".join(
        f'      <li><a href="{h["slug"]}.html">{esc(h["title"])}</a></li>'
        for h in HUBS if h["slug"] != hub["slug"])
    intro = "\n".join(f"  <p>{esc(p)}</p>" for p in hub["intro"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(hub['title'])} - Flightlog Japan</title>
<meta name="description" content="{esc(hub['desc'])}">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="../favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="stylesheet" href="../style.css">
<link rel="canonical" href="{url}">
<meta property="og:site_name" content="Flightlog Japan">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(hub['title'])}">
<meta property="og:description" content="{esc(hub['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="en_US">
<meta property="og:image" content="{esc(og_img)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{esc(og_img)}">
{ld_html}
</head>
<body>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="../index.html">Flight<span>log</span> Japan</a>
    <nav class="site-nav">
      <a href="../index.html">Articles</a>
      <a href="../about.html">About</a>
    </nav>
  </div>
</header>

<main class="wrap">
<article class="post">
  <h1>{esc(hub['title'])}</h1>
  <div class="meta">Topic guide · Written by someone who works on Japan's railways</div>
{intro}
</article>
{chr(10).join(sections)}
  <section class="post-section">
    <div class="section-head"><h2>Common questions</h2></div>
{faq_html}
  </section>
  <section class="post-section">
    <div class="section-head"><h2>More topic guides</h2></div>
    <ul>
{other_hubs}
    </ul>
  </section>
  <a class="back-link" href="../index.html">← Back to articles</a>
</main>

<footer class="site-footer">
  <div class="wrap">
    <nav>
      <a href="../index.html">Articles</a>
      <a href="../about.html">About</a>
      <a href="../privacy.html">Privacy &amp; Disclosure</a>
      <a href="../terms.html">Terms</a>
      <a href="../contact.html">Contact</a>
    </nav>
    <p>&copy; 2026 Flightlog Japan</p>
  </div>
</footer>

<script src="../site.js" defer></script>
</body>
</html>
"""


cards = card_data()
out = root / "guides"
out.mkdir(exist_ok=True)
changed = 0
for hub in HUBS:
    page = out / f"{hub['slug']}.html"
    text = build(hub, cards)
    if not page.exists() or page.read_text(encoding="utf-8") != text:
        page.write_text(text, encoding="utf-8")
        changed += 1
print(f"hubs: {changed} pages written")
