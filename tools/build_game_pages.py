"""Build the per-game landing pages (games/<slug>/index.html) and sitemap.xml.

Content for every title lives in tools/game_pages_data.py. Media lives in assets/games/<slug>/:
screenshots (from tools/build_game_media.py), hero-bg.webp, og.jpg, icon.webp and either a gameplay
loop (gameplay.mp4 + gameplay-poster.webp, cut with ffmpeg from the raw promo captures in
Desktop/FribbeGamesPromo/_work_*/yt.avi: ~15 s, no audio, 540x960 or 960x540, libx264 crf 28,
+faststart) or a still phone.webp.

The script also links each homepage card to its page and rewrites sitemap.xml. Run from the repo root:
    py tools/build_game_pages.py
"""
from __future__ import annotations

import html
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from game_pages_data import GAMES  # noqa: E402
from guide_data import GUIDES  # noqa: E402

SITE = "https://fribbegames.se"
TODAY = "2026-12-15"  # video uploadDate in the JSON-LD
PLAY_DEV = "https://play.google.com/store/apps/dev?id=8385019730974479116"
BY_SLUG = {g["slug"]: g for g in GAMES}

STATIC_PAGES = [
    ("/", "1.0"), ("/games/", "0.9"), ("/press/", "0.5"), ("/support.html", "0.6"), ("/beta.html", "0.5"),
    ("/privacy.html", "0.3"), ("/data-deletion.html", "0.3"), ("/terms.html", "0.3"),
]

e = html.escape


def play_url(game: dict) -> str:
    return f"https://play.google.com/store/apps/details?id={game['package']}"


def play_link(game: dict, placement: str) -> str:
    """Play URL with a campaign code, so Play Console shows clicks from the site per button
    (Store performance > Tracked channels (UTM)). No cookies or scripts on the site."""
    ref = f"utm_source%3Dfribbegames.se%26utm_medium%3Dwebsite%26utm_campaign%3D{placement}"
    return f"{play_url(game)}&amp;referrer={ref}"


def page_url(game: dict) -> str:
    return f"{SITE}/games/{game['slug']}/"


def media(game: dict) -> str:
    return f"/assets/games/{game['slug']}/"


def is_app(game: dict) -> bool:
    return game.get("kind") == "app"


def wide(game: dict) -> bool:
    return game.get("orientation") == "landscape"


def home_cards() -> dict[str, dict]:
    """Image, tags and pitch of every card on the homepage, by card id."""
    s = (ROOT / "index.html").read_text(encoding="utf-8")
    cards = {}
    for m in re.finditer(r'<article class="game" id="([^"]+)".*?</article>', s, re.S):
        block = m.group(0)
        img = re.search(r'<img src="([^"]+)"', block).group(1)
        tags = re.search(r'<div class="tags">(.*?)</div>', block).group(1)
        pitch = re.search(r'</h3>\s*<p>(.*?)</p>', block, re.S).group(1)
        cards[m.group(1)] = {"img": "/" + img.lstrip("/"), "tags": tags, "pitch": pitch}
    return cards


def json_ld(game: dict) -> str:
    base = SITE + media(game)
    url = page_url(game)
    item = {
        "@type": "MobileApplication" if is_app(game) else ["VideoGame", "MobileApplication"],
        "@id": f"{url}#{'app' if is_app(game) else 'game'}",
        "name": game["full_name"],
        "alternateName": game["name"],
        "url": url,
        "description": game["meta_description"],
        "genre": game["genres"],
        "operatingSystem": "Android",
        "applicationCategory": "WeatherApplication" if is_app(game) else "GameApplication",
        "inLanguage": "en",
        "image": base + "og.jpg",
        "screenshot": [base + s for s, _ in game["screenshots"]],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR",
                   "availability": "https://schema.org/InStock", "url": play_url(game)},
        "installUrl": play_url(game),
        "sameAs": play_url(game),
        "author": {"@id": f"{SITE}/#organization"},
        "publisher": {"@id": f"{SITE}/#organization"},
    }
    if not is_app(game):
        item["gamePlatform"] = "Android"
    graph = [
        item,
        {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "FribbeGames",
         "url": f"{SITE}/", "logo": f"{SITE}/assets/apple-touch-icon.png", "sameAs": [PLAY_DEV]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Apps" if is_app(game) else "Games",
             "item": f"{SITE}/games/"},
            {"@type": "ListItem", "position": 3, "name": game["name"], "item": url},
        ]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in game["faq"]]},
    ]
    video = game.get("video")
    if video:
        graph.append({
            "@type": "VideoObject",
            "name": f"{game['full_name']} gameplay",
            "description": video["alt"],
            "thumbnailUrl": base + "gameplay-poster.webp",
            "contentUrl": base + "gameplay.mp4",
            "uploadDate": f"{TODAY}T00:00:00+01:00",
            "duration": video["duration"],
        })
    data = {"@context": "https://schema.org", "@graph": graph}
    return json.dumps(data, indent=2, ensure_ascii=False).replace("</", "<\\/")


HEADER = """    <a class="skip" href="#main">Skip to content</a>
    <header>
      <div class="wrap nav">
        <a class="brand" href="/" aria-label="FribbeGames home">
          <img src="/assets/fribbegames-wordmark.webp" alt="FribbeGames" width="213" height="71">
        </a>
        <button class="menu" aria-expanded="false" aria-controls="navigation">Menu ☰</button>
        <nav class="navlinks" id="navigation" aria-label="Main navigation">
          <a href="/games/" aria-current="page">Our games</a>
          <a href="/#about">About</a>
          <a href="/support.html">Support</a>
          <a href="/beta.html">Beta testing</a>
          <a class="contact" href="mailto:fribbegames@outlook.com">Get in touch ↗</a>
        </nav>
      </div>
    </header>"""

FOOTER = """    <footer>
      <div class="wrap">
        <div class="footer-top">
          <a class="footer-brand" href="/">
            <img src="/assets/favicon.png" width="33" height="33" alt="">FribbeGames</a>
          <nav class="footer-links" aria-label="Footer navigation">
            <a href="/games/">Our games</a>
            <a href="/support.html">Support</a>
            <a href="/beta.html">Beta testing</a>
            <a href="/press/">Press kit</a>
            <a href="/privacy.html">Privacy policy</a>
            <a href="/terms.html">Terms of service</a>
            <a href="/data-deletion.html">Data deletion</a>
          </nav>
        </div>
        <div class="footer-bottom">
          <span>© 2026 FribbeGames. Made in Sweden.</span>
          <span>Small studio. Big curiosity.</span>
        </div>
      </div>
    </footer>"""


def related_html(game: dict, cards: dict[str, dict]) -> str:
    out = []
    for slug in game["related"]:
        other = BY_SLUG[slug]
        card = cards[other["home_card"]]
        out.append(f"""            <a class="gp-related-card" href="/games/{slug}/">
              <img src="{card['img']}" alt="" loading="lazy" width="540" height="960">
              <span class="tags">{card['tags']}</span>
              <strong>{e(other['name'])}</strong>
              <span>{card['pitch']}</span>
            </a>""")
    return "\n".join(out)


def phone_html(game: dict) -> str:
    base = media(game)
    w, h = (960, 540) if wide(game) else (540, 960)
    video = game.get("video")
    if video:
        inner = (f'<video muted loop playsinline preload="none" poster="{base}gameplay-poster.webp" '
                 f'width="{w}" height="{h}" aria-label="{e(video["alt"])}">\n'
                 f'              <source src="{base}gameplay.mp4" type="video/mp4">\n            </video>\n'
                 f'            <button type="button" class="gp-video-toggle" aria-label="Pause gameplay video">'
                 f'<span aria-hidden="true"></span></button>')
    else:
        inner = f'<img src="{base}phone.webp" alt="{e(game["phone_alt"])}" width="{w}" height="{h}">'
    cls = "gp-phone gp-phone--wide" if wide(game) else "gp-phone"
    return f'          <div class="{cls}">\n            {inner}\n          </div>'


def render(game: dict, cards: dict[str, dict]) -> str:
    base = media(game)
    url = page_url(game)
    name = e(game["name"])
    app = is_app(game)
    shot_w, shot_h = (960, 540) if wide(game) else (540, 960)

    facts = "\n".join(f"            <div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in game["facts"])
    features = "\n".join(
        f"""          <article class="gp-feature">
            <span class="gp-num">{i:02d}</span>
            <h3>{e(t)}</h3>
            <p>{e(body)}</p>
          </article>""" for i, (t, body) in enumerate(game["features"], 1))
    loop = "\n".join(
        f"""          <li><span class="gp-num">{i:02d}</span><strong>{e(t)}</strong><span>{e(body)}</span></li>"""
        for i, (t, body) in enumerate(game["loop"], 1))
    shots = "\n".join(
        f"""            <li><img src="{base}{f}" alt="{e(alt)}" loading="lazy" decoding="async" width="{shot_w}" height="{shot_h}"></li>"""
        for f, alt in game["screenshots"])
    faq = "\n".join(
        f"""          <details class="faq"{' open' if i == 0 else ''}>
            <summary>{e(q)}</summary>
            <p>{e(a)}</p>
          </details>""" for i, (q, a) in enumerate(game["faq"]))
    chips = "".join(f"<li>{e(g)}</li>" for g in game["genres"])
    hero_bg = "hero-bg.webp"
    shots_class = "gp-shots gp-shots--wide" if wide(game) else "gp-shots"
    crumb = "Apps" if app else "Games"
    features_title = f"What {name} does" if app else f"What you do in {name}"
    more_title = "Games from the same studio" if app else f"If you like {name}"
    free_line = (f"{e(game['full_name'])} is free on Google Play for Android phones."
                 if app else f"{e(game['full_name'])} is free on Google Play for Android.")

    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <meta name="theme-color" content="#111411">
    <title>{e(game['seo_title'])}</title>
    <meta name="description" content="{e(game['meta_description'])}">
    <link rel="canonical" href="{url}">
    <meta property="og:title" content="{e(game['seo_title'])}">
    <meta property="og:description" content="{e(game['meta_description'])}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="FribbeGames">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{SITE}{base}og.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="{e(game['hero_alt'])}">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" type="image/png" href="/assets/favicon.png">
    <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
    <link rel="preload" as="image" href="{base}{'gameplay-poster.webp' if game.get('video') else 'phone.webp'}">
    <link rel="stylesheet" href="/style.css">
    <script src="/app.js" defer></script>
    <script type="application/ld+json">
{json_ld(game)}
    </script>
  </head>
  <body class="gp" style="--gp-accent:{game['accent']};--gp-glow:{game['glow']}">
{HEADER}
    <main id="main">
      <section class="gp-hero">
        <div class="gp-hero-bg" style="background-image:url('{base}{hero_bg}')" aria-hidden="true"></div>
        <div class="wrap gp-hero-grid{' gp-hero-grid--wide' if wide(game) else ''}">
          <div class="gp-hero-text">
            <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/games/{'#apps' if app else ''}">{crumb}</a> / <span aria-current="page">{name}</span></nav>
            <div class="eyebrow">{e(game['kicker'])}</div>
            <h1>{e(game['full_name'])}</h1>
            <p class="gp-tagline">{e(game['tagline'])}</p>
            <p class="gp-intro">{e(game['intro'])}</p>
            <div class="actions">
              <a class="btn gp-play" href="{play_link(game, 'game_hero')}" target="_blank" rel="noopener noreferrer" aria-label="Get {name} on Google Play"><span class="gp-play-icon" aria-hidden="true"></span>Get it on Google Play</a>
              <a class="textlink" href="{'guide/' if game['slug'] in GUIDES else '#screenshots'}">{'Read the guide →' if game['slug'] in GUIDES else 'See screenshots ↓'}</a>
            </div>
            <ul class="gp-chips" aria-label="{'Categories' if app else 'Genres'}">{chips}</ul>
          </div>
{phone_html(game)}
        </div>
      </section>

      <section class="wrap gp-section" aria-labelledby="features-title">
        <div class="sectionhead">
          <div>
            <div class="eyebrow">{'The app' if app else 'The game'}</div>
            <h2 id="features-title">{features_title}</h2>
          </div>
          <p>{e(game['features_intro'])}</p>
        </div>
        <div class="gp-features">
{features}
        </div>
      </section>

      <section class="gp-band" id="screenshots" aria-labelledby="shots-title">
        <div class="wrap">
          <div class="sectionhead">
            <div>
              <div class="eyebrow">Screenshots</div>
              <h2 id="shots-title">A look inside {name}</h2>
            </div>
            <div class="gp-shots-nav">
              <button type="button" class="gp-arrow" data-dir="-1" aria-label="Previous screenshots">←</button>
              <button type="button" class="gp-arrow" data-dir="1" aria-label="Next screenshots">→</button>
            </div>
          </div>
          <ul class="{shots_class}" tabindex="0" aria-label="{name} screenshots">
{shots}
          </ul>
        </div>
      </section>

      <section class="wrap gp-section gp-split" aria-labelledby="loop-title">
        <div>
          <div class="eyebrow">{'How it works' if app else 'How it plays'}</div>
          <h2 id="loop-title">{e(game['loop_title'])}</h2>
          <ol class="gp-loop">
{loop}
          </ol>
        </div>
        <div>
          <div class="eyebrow">{'App facts' if app else 'Game facts'}</div>
          <h2>At a glance</h2>
          <dl class="gp-facts">
{facts}
          </dl>
        </div>
      </section>

      <section class="wrap gp-section gp-faq" aria-labelledby="faq-title">
        <div>
          <div class="eyebrow">FAQ</div>
          <h2 id="faq-title">Questions about {name}</h2>
          <p class="gp-muted">{f'Tips and numbers: <a class="textlink" href="guide/">{name} guide</a>. ' if game['slug'] in GUIDES else ''}Something else? <a class="textlink" href="/support.html">Contact player support</a></p>
        </div>
        <div>
{faq}
        </div>
      </section>

      <section class="gp-cta">
        <div class="wrap gp-cta-inner">
          <img src="{base}icon.webp" alt="" width="96" height="96" loading="lazy">
          <div>
            <h2>{e(game['cta'])}</h2>
            <p>{free_line}</p>
          </div>
          <a class="btn gp-play" href="{play_link(game, 'game_cta')}" target="_blank" rel="noopener noreferrer" aria-label="Get {name} on Google Play"><span class="gp-play-icon" aria-hidden="true"></span>Get it on Google Play</a>
        </div>
      </section>

      <section class="wrap gp-section" aria-labelledby="more-title">
        <div class="sectionhead">
          <div>
            <div class="eyebrow">More from FribbeGames</div>
            <h2 id="more-title">{more_title}</h2>
          </div>
          <a class="textlink" href="/games/">All games →</a>
        </div>
        <div class="gp-related">
{related_html(game, cards)}
        </div>
      </section>
    </main>
{FOOTER}
  </body>
</html>
"""



GROUPS = [
    ("idle", "Idle and tycoon games",
     "Build something that keeps growing while you are away: dungeons, bakeries, gardens, harbors and space stations.",
     ["delvenomics", "moon-bakery", "lumen-grove", "cinderquay", "orbit-station", "oathdelver"]),
    ("puzzle", "Puzzle and relaxing games",
     "Daily brain teasers, clever little puzzles and calm coloring, made to be played at your own pace.",
     ["ponderwick", "cratewhirl", "rune-razzle", "tintwell", "purrhaven"]),
    ("action", "Arcade and strategy games",
     "Quick runs, well-timed casts and towers against a candy swarm.",
     ["sugar-swarm", "gold-rush", "boltglide"]),
    ("apps", "Apps", "Useful tools from the same studio.", ["weatherblend"]),
]


def render_hub(cards: dict[str, dict]) -> str:
    url = f"{SITE}/games/"
    listed = [slug for _, _, _, slugs in GROUPS for slug in slugs]
    assert sorted(listed) == sorted(BY_SLUG), "every page must be in exactly one group"
    sections = []
    for key, title, blurb, slugs in GROUPS:
        items = "\n".join(
            f"""            <a class="gp-related-card" href="/games/{slug}/">
              <img src="{cards[BY_SLUG[slug]['home_card']]['img']}" alt="" loading="lazy" width="540" height="960">
              <span class="tags">{cards[BY_SLUG[slug]['home_card']]['tags']}</span>
              <strong>{e(BY_SLUG[slug]['full_name'])}</strong>
              <span>{cards[BY_SLUG[slug]['home_card']]['pitch']}</span>
            </a>""" for slug in slugs)
        sections.append(f"""      <section class="wrap gp-section gp-hub-group" id="{key}" aria-labelledby="{key}-title">
        <div class="sectionhead">
          <div>
            <div class="eyebrow">{len(slugs)} {'app' if key == 'apps' else 'games'}</div>
            <h2 id="{key}-title">{title}</h2>
          </div>
          <p>{blurb}</p>
        </div>
        <div class="gp-related">
{items}
        </div>
      </section>""")
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": url, "url": url, "name": "Free Android games by FribbeGames",
         "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": f"{SITE}/#organization"},
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i, "url": page_url(BY_SLUG[slug]), "name": BY_SLUG[slug]["full_name"]}
             for i, slug in enumerate(listed, 1)]}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Games", "item": url}]},
    ]}
    ld = json.dumps(data, indent=2, ensure_ascii=False).replace("</", "<\\/")
    title = "Free Android Games: Idle, Puzzle & Arcade | FribbeGames"
    desc = ("All FribbeGames titles for Android: idle tycoon games, cozy puzzles, a cat café merge game, "
            "tower defense and arcade runners. Free on Google Play.")
    jump = " · ".join(f'<a href="#{k}">{t}</a>' for k, t, _, _ in GROUPS)
    body = "\n\n".join(sections)
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <meta name="theme-color" content="#111411">
    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}">
    <link rel="canonical" href="{url}">
    <meta property="og:title" content="{e(title)}">
    <meta property="og:description" content="{e(desc)}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="FribbeGames">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{SITE}/assets/og-image.png">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="FribbeGames logo: an orange pixel-art cat above the FribbeGames wordmark">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" type="image/png" href="/assets/favicon.png">
    <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
    <link rel="stylesheet" href="/style.css">
    <script src="/app.js" defer></script>
    <script type="application/ld+json">
{ld}
    </script>
  </head>
  <body class="gp">
{HEADER}
    <main id="main">
      <section class="wrap gp-hub-head">
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / <span aria-current="page">Games</span></nav>
        <div class="eyebrow">Made in Sweden · Free on Google Play</div>
        <h1>Free Android games by FribbeGames</h1>
        <p class="gp-intro">{len(listed) - 1} games and one app from a small independent studio. Pick a genre, read about a game and try it on Google Play.</p>
        <p class="gp-hub-jump">{jump}</p>
      </section>

{body}
    </main>
{FOOTER}
  </body>
</html>
"""


def update_homepage() -> None:
    """Point the homepage's structured data at the game pages and tag its Play buttons."""
    path = ROOT / "index.html"
    s = path.read_text(encoding="utf-8")
    m = re.search(r'(<script type="application/ld\+json">\n)(.*?)(\n    </script>)', s, re.S)
    data = json.loads(m.group(2))
    by_url = {page_url(g): g for g in GAMES}
    keep = [n for n in data["@graph"] if n.get("url") not in by_url and n.get("@type") != "ItemList"]
    for node in keep:
        if node.get("@type") == "Organization":
            node["sameAs"] = [PLAY_DEV]
    keep.append({"@type": "ItemList", "@id": f"{SITE}/#games", "name": "FribbeGames games and apps",
                 "itemListElement": [{"@type": "ListItem", "position": i, "url": page_url(g), "name": g["full_name"]}
                                     for i, g in enumerate(GAMES, 1)]})
    data["@graph"] = keep
    s = s[:m.start(2)] + json.dumps(data, indent=2, ensure_ascii=False) + s[m.end(2):]
    for g in GAMES:
        plain = f'href="{play_url(g)}"'
        s = s.replace(plain, f'href="{play_link(g, "home_card")}"')
    path.write_text(s, encoding="utf-8", newline="")



def head(title: str, desc: str, url: str, ld: dict, og_image: str, og_alt: str, og_type: str = "website") -> str:
    data = json.dumps(ld, indent=2, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <meta name="theme-color" content="#111411">
    <title>{e(title)}</title>
    <meta name="description" content="{e(desc)}">
    <link rel="canonical" href="{url}">
    <meta property="og:title" content="{e(title)}">
    <meta property="og:description" content="{e(desc)}">
    <meta property="og:type" content="{og_type}">
    <meta property="og:site_name" content="FribbeGames">
    <meta property="og:url" content="{url}">
    <meta property="og:image" content="{og_image}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:image:alt" content="{e(og_alt)}">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" type="image/png" href="/assets/favicon.png">
    <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
    <link rel="stylesheet" href="/style.css">
    <script src="/app.js" defer></script>
    <script type="application/ld+json">
{data}
    </script>
  </head>"""


def block_html(block: tuple) -> str:
    kind = block[0]
    if kind == "p":
        return f"          <p>{e(block[1])}</p>"
    if kind == "tip":
        return f'          <p class="gd-tip"><strong>Tip</strong> {e(block[1])}</p>'
    if kind in ("ul", "ol"):
        items = "\n".join(f"            <li>{e(x)}</li>" for x in block[1])
        return f"          <{kind}>\n{items}\n          </{kind}>"
    if kind == "table":
        heads = "".join(f"<th scope=\"col\">{e(h)}</th>" for h in block[1])
        rows = "\n".join("              <tr>" + "".join(
            (f'<th scope="row">{e(c)}</th>' if j == 0 else f"<td>{e(c)}</td>") for j, c in enumerate(r)) + "</tr>"
            for r in block[2])
        return (f'          <div class="gd-table"><table>\n            <thead><tr>{heads}</tr></thead>\n'
                f"            <tbody>\n{rows}\n            </tbody>\n          </table></div>")
    raise ValueError(kind)


def render_guide(game: dict, guide: dict) -> str:
    url = page_url(game) + "guide/"
    base = media(game)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": url + "#article", "headline": guide["h1"], "description": guide["meta_description"],
         "url": url, "inLanguage": "en", "image": SITE + base + "og.jpg", "dateModified": TODAY,
         "author": {"@id": f"{SITE}/#organization"}, "publisher": {"@id": f"{SITE}/#organization"},
         "about": {"@id": page_url(game) + "#game"}},
        {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "FribbeGames", "url": f"{SITE}/",
         "logo": f"{SITE}/assets/apple-touch-icon.png", "sameAs": [PLAY_DEV]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Games", "item": f"{SITE}/games/"},
            {"@type": "ListItem", "position": 3, "name": game["name"], "item": page_url(game)},
            {"@type": "ListItem", "position": 4, "name": "Guide", "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in guide["faq"]]},
    ]}
    toc = "\n".join(f'            <li><a href="#{sec["id"]}">{e(sec["title"])}</a></li>' for sec in guide["sections"])
    sections = "\n\n".join(
        f'        <section id="{sec["id"]}" aria-labelledby="{sec["id"]}-title">\n'
        f'          <h2 id="{sec["id"]}-title">{e(sec["title"])}</h2>\n'
        + "\n".join(block_html(b) for b in sec["blocks"]) + "\n        </section>"
        for sec in guide["sections"])
    faq = "\n".join(
        f"""          <details class="faq">
            <summary>{e(q)}</summary>
            <p>{e(a)}</p>
          </details>""" for q, a in guide["faq"])
    name = e(game["name"])
    return head(guide["seo_title"], guide["meta_description"], url, ld, SITE + base + "og.jpg", game["hero_alt"], "article") + f"""
  <body class="gp" style="--gp-accent:{game['accent']};--gp-glow:{game['glow']}">
{HEADER}
    <main id="main">
      <div class="wrap gd">
        <header class="gd-head">
          <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/games/">Games</a> / <a href="/games/{game['slug']}/">{name}</a> / <span aria-current="page">Guide</span></nav>
          <div class="eyebrow">Player guide · Updated {e(guide['updated'])}</div>
          <h1>{e(guide['h1'])}</h1>
          <p class="gp-intro">{e(guide['intro'])}</p>
        </header>
        <div class="gd-layout">
          <nav class="gd-toc" aria-label="Contents">
            <strong>Contents</strong>
            <ol>
{toc}
            <li><a href="#guide-faq">Questions</a></li>
            </ol>
            <a class="btn gp-play" href="{play_link(game, 'guide')}" target="_blank" rel="noopener noreferrer" aria-label="Get {name} on Google Play"><span class="gp-play-icon" aria-hidden="true"></span>Get it on Google Play</a>
          </nav>
          <article class="gd-body">
{sections}

        <section id="guide-faq" aria-labelledby="guide-faq-title">
          <h2 id="guide-faq-title">Questions about {name}</h2>
{faq}
        </section>
          <p class="gp-muted">More about the game: <a class="textlink" href="/games/{game['slug']}/">{e(game['full_name'])}</a>. Found a mistake? <a class="textlink" href="/support.html">Tell us</a>.</p>
          </article>
        </div>
      </div>
    </main>
{FOOTER}
  </body>
</html>
"""


def render_press(cards: dict[str, dict]) -> str:
    url = f"{SITE}/press/"
    games = [g for g in GAMES if not is_app(g)]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "AboutPage", "@id": url, "url": url, "name": "FribbeGames press kit",
         "about": {"@id": f"{SITE}/#organization"}},
        {"@type": "Organization", "@id": f"{SITE}/#organization", "name": "FribbeGames", "url": f"{SITE}/",
         "logo": f"{SITE}/assets/fribbegames.png", "email": "fribbegames@outlook.com",
         "address": {"@type": "PostalAddress", "addressCountry": "SE"}, "sameAs": [PLAY_DEV]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": "Press kit", "item": url}]},
    ]}
    rows = []
    for g in GAMES:
        b = media(g)
        genre = next(v for k, v in g["facts"] if k in ("Genre", "Type"))
        price = next(v for k, v in g["facts"] if k == "Price")
        files = [f'<a href="{b}og.jpg" download>Key art (1200x630)</a>',
                 f'<a href="{b}icon.webp" download>Icon</a>']
        if g.get("video"):
            files.append(f'<a href="{b}gameplay.mp4" download>Gameplay clip (MP4)</a>')
        files.append(f'<a href="/games/{g["slug"]}/#screenshots">Screenshots</a>')
        rows.append(f"""          <article class="pk-game" id="{g['slug']}">
            <img src="{b}icon.webp" alt="" width="72" height="72" loading="lazy">
            <div>
              <h3>{e(g['full_name'])}</h3>
              <p class="pk-meta">{e(genre)} · Android · {e(price)}</p>
              <p>{e(g['intro'])}</p>
              <p class="pk-links"><a class="textlink" href="/games/{g['slug']}/">Game page</a> · <a class="textlink" href="{play_link(g, 'press')}" target="_blank" rel="noopener noreferrer">Google Play</a> · {' · '.join(files)}</p>
            </div>
          </article>""")
    title = "Press Kit – FribbeGames, Indie Android Games from Sweden"
    desc = ("Press kit for FribbeGames, an indie studio in Sweden: studio facts, logos, key art, gameplay "
            f"clips and fact sheets for {sum(not is_app(g) for g in GAMES)} Android games and one app.")
    logos = [("fribbegames.png", "Logo with cat", "1000x667"), ("fribbegames34.png", "Wide wordmark", "1000x333"),
             ("fribbegamesikon.png", "Cat icon", "809x800")]
    logo_html = "\n".join(
        f"""            <figure>
              <img src="/assets/{f}" alt="FribbeGames {e(label.lower())}" loading="lazy">
              <figcaption>{e(label)} · PNG {size} · <a class="textlink" href="/assets/{f}" download>Download</a></figcaption>
            </figure>""" for f, label, size in logos)
    body = "\n".join(rows)
    return head(title, desc, url, ld, f"{SITE}/assets/og-image.png",
                "FribbeGames logo: an orange pixel-art cat above the FribbeGames wordmark") + f"""
  <body class="gp">
{HEADER}
    <main id="main">
      <section class="wrap gp-hub-head">
        <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / <span aria-current="page">Press kit</span></nav>
        <div class="eyebrow">For press, creators and curators</div>
        <h1>FribbeGames press kit</h1>
        <p class="gp-intro">Everything you need to write about or make a video of a FribbeGames title. You may use these images, clips and texts for coverage of our games. Need something else or higher-resolution files? Email <a class="textlink" href="mailto:fribbegames@outlook.com">fribbegames@outlook.com</a>.</p>
      </section>

      <section class="wrap gp-section gp-split" aria-labelledby="studio-title">
        <div>
          <div class="eyebrow">The studio</div>
          <h2 id="studio-title">About FribbeGames</h2>
          <p>FribbeGames is a small independent game studio in Sweden. It makes free mobile games for Android: idle tycoons, cozy puzzles, a cat café merge game, tower defense and arcade runners, plus the weather app WeatherBlend. The name comes from Fribbe, the studio cat.</p>
          <p>Every game is free to play. Ads are always optional rewarded videos that players choose to watch; there are no forced ads between levels.</p>
        </div>
        <div>
          <div class="eyebrow">Fact sheet</div>
          <h2>At a glance</h2>
          <dl class="gp-facts">
            <div><dt>Developer</dt><dd>FribbeGames</dd></div>
            <div><dt>Based in</dt><dd>Sweden</dd></div>
            <div><dt>Platform</dt><dd>Android (Google Play)</dd></div>
            <div><dt>Released</dt><dd>{len(games)} games and 1 app</dd></div>
            <div><dt>Business model</dt><dd>Free to play, optional rewarded ads and in-app purchases</dd></div>
            <div><dt>Website</dt><dd><a class="textlink" href="/">fribbegames.se</a></dd></div>
            <div><dt>Google Play</dt><dd><a class="textlink" href="{PLAY_DEV}" target="_blank" rel="noopener noreferrer">Developer page</a></dd></div>
            <div><dt>Press contact</dt><dd><a class="textlink" href="mailto:fribbegames@outlook.com">fribbegames@outlook.com</a></dd></div>
          </dl>
        </div>
      </section>

      <section class="gp-band" aria-labelledby="logos-title">
        <div class="wrap">
          <div class="sectionhead">
            <div>
              <div class="eyebrow">Brand</div>
              <h2 id="logos-title">Logos</h2>
            </div>
            <p>Transparent PNG files. Please don't change the colors or redraw the cat.</p>
          </div>
          <div class="pk-logos">
{logo_html}
          </div>
        </div>
      </section>

      <section class="wrap gp-section" aria-labelledby="titles-title">
        <div class="sectionhead">
          <div>
            <div class="eyebrow">Fact sheets</div>
            <h2 id="titles-title">Games and apps</h2>
          </div>
          <p>Short description, genre, links and media for every title.</p>
        </div>
        <div class="pk-list">
{body}
        </div>
      </section>
    </main>
{FOOTER}
  </body>
</html>
"""


def check_media(game: dict) -> None:
    need = [f for f, _ in game["screenshots"]] + ["hero-bg.webp", "og.jpg", "icon.webp"]
    need += ["gameplay.mp4", "gameplay-poster.webp"] if game.get("video") else ["phone.webp"]
    folder = ROOT / "assets" / "games" / game["slug"]
    missing = [f for f in need if not (folder / f).exists()]
    if missing:
        raise SystemExit(f"missing media for {game['slug']}: {', '.join(missing)}")


def link_homepage(game: dict) -> None:
    """Point the game's homepage card and its JSON-LD entry at the landing page."""
    path = ROOT / "index.html"
    s = path.read_text(encoding="utf-8")
    card = game["home_card"]
    href = f"/games/{game['slug']}/"
    s = s.replace(f'"url": "{SITE}/#{card}"', f'"url": "{page_url(game)}"')
    start = s.index(f'<article class="game" id="{card}"')
    end = s.index("</article>", start)
    block = s[start:end]
    if 'class="game-more"' not in block:
        store = block.rindex('Get it on Google Play</a>') + len('Get it on Google Play</a>')
        link = (f'\n              <a class="game-more" href="{href}">'
                f'More about {e(game["name"])} <span aria-hidden="true">→</span></a>')
        block = block[:store] + link + block[store:]
        block = re.sub(r"<h3>([^<]+)</h3>", rf'<h3><a href="{href}">\1</a></h3>', block, count=1)
        s = s[:start] + block + s[end:]
    path.write_text(s, encoding="utf-8", newline="")


def last_modified(loc: str) -> str:
    """Date the page's file last changed: its last commit, or today if it has uncommitted changes."""
    rel = loc[len(SITE) + 1:]
    rel = rel + "index.html" if rel == "" or rel.endswith("/") else rel
    git = ["git", "-C", str(ROOT)]
    dirty = subprocess.run(git + ["diff", "--numstat", "HEAD", "--", rel], capture_output=True, text=True).stdout.strip()
    stamp = "" if dirty else subprocess.run(git + ["log", "-1", "--format=%cs", "--", rel],
                                            capture_output=True, text=True).stdout.strip()
    return stamp or date.today().isoformat()


def write_sitemap() -> None:
    urls = [(SITE + path, prio) for path, prio in STATIC_PAGES]
    urls[1:1] = [(page_url(g), "0.8") for g in GAMES] + [(page_url(BY_SLUG[k]) + "guide/", "0.7") for k in GUIDES]
    body = "".join(
        f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{last_modified(loc)}</lastmod>\n    <priority>{prio}</priority>\n  </url>\n"
        for loc, prio in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n",
        encoding="utf-8", newline="\n")


def main() -> None:
    cards = home_cards()
    for game in GAMES:
        check_media(game)
        out = ROOT / "games" / game["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(game, cards), encoding="utf-8", newline="\n")
        print("wrote", out.relative_to(ROOT).as_posix())
    for slug, guide in GUIDES.items():
        out = ROOT / "games" / slug / "guide" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render_guide(BY_SLUG[slug], guide), encoding="utf-8", newline="\n")
        print("wrote", out.relative_to(ROOT).as_posix())
    press = ROOT / "press" / "index.html"
    press.parent.mkdir(exist_ok=True)
    press.write_text(render_press(cards), encoding="utf-8", newline="\n")
    print("wrote press/index.html")
    hub = ROOT / "games" / "index.html"
    hub.write_text(render_hub(cards), encoding="utf-8", newline="\n")
    print("wrote games/index.html")
    for game in GAMES:
        link_homepage(game)
    update_homepage()
    write_sitemap()
    print("wrote sitemap.xml")


if __name__ == "__main__":
    main()
