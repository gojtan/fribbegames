"""Build the per-game landing pages (games/<slug>/index.html) and sitemap.xml.

Each game is one entry in GAMES below. Text is written for search: one main
keyword phrase per game in the title, description, H1 subtitle and a few times
in the body. Media lives in assets/games/<slug>/.

Run from the repository root:
    py tools/build_game_pages.py
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://fribbegames.se"
TODAY = "2026-12-15"

GAMES: list[dict] = [
    {
        "slug": "delvenomics",
        "name": "Delvenomics",
        "full_name": "Delvenomics: Idle Dungeons",
        "package": "com.delvenomics.idledungeons",
        "home_card": "delvenomics",
        "seo_title": "Delvenomics – Idle Dungeon Tycoon for Android | FribbeGames",
        "meta_description": (
            "Build a dungeon empire in Delvenomics, an idle dungeon tycoon for Android. "
            "Send heroes on expeditions, hire managers, beat bosses and earn gold offline."
        ),
        "kicker": "Idle dungeon tycoon · Android",
        "tagline": "Grow one rat-infested cellar into an empire of 19 dungeons that earns gold while you sleep.",
        "intro": (
            "Delvenomics is an idle dungeon game where every tap grows your business. Send heroes on "
            "expeditions, level up your dungeons, hire managers to automate the work and watch the gold "
            "climb. Then prestige for Soul Coins and do it all again, faster and bigger."
        ),
        "genres": ["Idle", "Tycoon", "Management", "Incremental"],
        "accent": "#f2c15b",
        "glow": "#4b3bb8",
        "facts": [
            ("Genre", "Idle dungeon tycoon"),
            ("Platform", "Android phones (Google Play)"),
            ("Price", "Free, optional in-app purchases"),
            ("Ads", "Optional rewarded ads only"),
            ("Offline earnings", "Yes, managers keep working"),
            ("Cloud backup", "Yes, via Google Play Games"),
            ("Language", "English"),
            ("Developer", "FribbeGames, Sweden"),
        ],
        "features": [
            ("19 dungeons to discover",
             "From the Rat Cellar and the Haunted Library to the Dragon Keep, the Skyship Harbor and the "
             "Primordial Core. Every dungeon has its own hero and its own animated scene, and the deepest "
             "ones only open after several prestiges."),
            ("Level up to 1,000",
             "Push every dungeon up to level 1,000. Speed milestones make expeditions faster and faster, and "
             "x1, x10, x50 and Max buttons turn big upgrades into a single tap."),
            ("Hire managers, earn while away",
             "Managers keep every expedition running on its own. Close the game and come back to a pile of "
             "offline gold and a short report of what your dungeon empire earned."),
            ("Defeat dungeon bosses",
             "Every dungeon hides a boss, from the Rat King to the First Flame. Beat them at Bronze, Silver, "
             "Gold and Diamond rank to fill your Trophy Hall and earn permanent loot bonuses."),
            ("Prestige that always counts",
             "Reset your world for Soul Coins based on all the gold you have ever earned, so every run makes "
             "the next one stronger. Keep the coins for income or spend them on permanent Soul Talents."),
            ("Guild Hall and weekend events",
             "Complete daily contracts, invest in guild research and send dispatch teams for supply drops. "
             "Every weekend a fresh event world opens, and Blitz runs race against the clock."),
        ],
        "loop": [
            ("Send", "Send heroes into a dungeon and collect the gold they bring back."),
            ("Upgrade", "Level dungeons up and hit speed milestones for faster runs."),
            ("Automate", "Hire a manager so the dungeon runs while you are away."),
            ("Prestige", "Reset for Soul Coins and start the next run stronger."),
        ],
        "video": {
            "src": "gameplay.mp4",
            "poster": "gameplay-poster.webp",
            "alt": "Delvenomics gameplay: scrolling through dungeons with managers, levels and growing gold income",
            "duration": "PT17S",
        },
        "keyart": "keyart.webp",
        "hero_bg": "hero-bg.webp",
        "keyart_alt": "Delvenomics: Idle Dungeons key art, a golden treasure chest under a glowing dungeon arch",
        "screenshots": [
            ("empire.webp", "Build a dungeon empire: the dungeon list with gold income and upgrades"),
            ("dungeons.webp", "19 dungeons to discover, such as the Dragon Keep, Stormspire and Clockwork Sanctum"),
            ("levels.webp", "Level up to 1,000 with speed milestones in the Rat Cellar and Goblin Tunnels"),
            ("bosses.webp", "Defeat dungeon bosses like the Drowned Oracle for Bronze to Diamond trophies"),
            ("prestige.webp", "Soul Coin prestige that grows with all the gold you have earned"),
            ("guild.webp", "The Guild Hall with daily contracts, research, milestones and dispatch teams"),
            ("events.webp", "Weekend events and Blitz expeditions with their own rewards"),
            ("offline.webp", "Offline earnings: the welcome back report after time away"),
        ],
        "faq": [
            ("Is Delvenomics free to play?",
             "Yes. Delvenomics is free on Google Play. Optional in-app purchases offer Credits and time-saving "
             "upgrades, and optional rewarded ads give extra Credits or a short loot boost. There are no forced "
             "ads between screens."),
            ("Do I earn gold while the game is closed?",
             "Yes. Once a dungeon has a manager it keeps running while you are away. When you come back you "
             "collect your offline gold and see a short report of what your dungeon empire earned."),
            ("How does prestige work in Delvenomics?",
             "When you reset your world you earn Soul Coins based on all the gold you have ever earned. Keep "
             "them for a permanent income bonus or spend them on Soul Talents. Every prestige makes the next "
             "run faster, and new dungeons open after several prestiges."),
            ("How many dungeons are there?",
             "There are 19 dungeons, each with its own hero, animated scene and boss. Dungeons level up to "
             "level 1,000."),
            ("Can I move my progress to a new phone?",
             "Yes. Tap Save to cloud before you switch phones, then Load from cloud on the new device. The "
             "backup uses Google Play Games and is only made when you ask for it."),
            ("Which devices can play Delvenomics?",
             "Delvenomics is made for Android phones and is available on Google Play."),
        ],
        "related": ["delvebound", "moon-bakery", "lumen-grove"],
    },
]

# Homepage cards used for "More games" links: card id -> (name, short pitch, image, tags).
HOME_CARDS = {
    "delvebound": ("Oathdelver", "Pick your path and venture deeper. Face waves of enemies, find equipment and grow stronger.",
                   "/assets/delvebound-gameplay.webp", "Idle · RPG · Loot"),
    "moon-bakery": ("Moon Bakery", "Bake star cookies on a cheerful moon and grow a bakery across the galaxy.",
                    "/assets/moonbakery-gameplay.webp", "Idle · Clicker"),
    "lumen-grove": ("Lumen Grove", "Grow a glowing night garden on a floating island, one grove at a time.",
                    "/assets/lumengrove-gameplay.webp", "Idle · Relaxing"),
}

STATIC_PAGES = [
    ("/", "1.0"), ("/support.html", "0.6"), ("/beta.html", "0.5"),
    ("/privacy.html", "0.3"), ("/data-deletion.html", "0.3"), ("/terms.html", "0.3"),
]

e = html.escape


def play_url(game: dict) -> str:
    return f"https://play.google.com/store/apps/details?id={game['package']}"


def page_url(game: dict) -> str:
    return f"{SITE}/games/{game['slug']}/"


def json_ld(game: dict) -> str:
    base = f"/assets/games/{game['slug']}/"
    url = page_url(game)
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "VideoGame",
                "@id": f"{url}#game",
                "name": game["full_name"],
                "alternateName": game["name"],
                "url": url,
                "description": game["meta_description"],
                "genre": game["genres"],
                "gamePlatform": "Android",
                "operatingSystem": "Android",
                "applicationCategory": "GameApplication",
                "inLanguage": "en",
                "image": SITE + base + game["keyart"],
                "screenshot": [SITE + base + s for s, _ in game["screenshots"]],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR",
                           "availability": "https://schema.org/InStock", "url": play_url(game)},
                "installUrl": play_url(game),
                "sameAs": play_url(game),
                "author": {"@id": f"{SITE}/#organization"},
                "publisher": {"@id": f"{SITE}/#organization"},
            },
            {
                "@type": "Organization",
                "@id": f"{SITE}/#organization",
                "name": "FribbeGames",
                "url": f"{SITE}/",
                "logo": f"{SITE}/assets/apple-touch-icon.png",
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{SITE}/"},
                    {"@type": "ListItem", "position": 2, "name": "Games", "item": f"{SITE}/#games"},
                    {"@type": "ListItem", "position": 3, "name": game["name"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in game["faq"]
                ],
            },
        ],
    }
    video = game.get("video")
    if video:
        data["@graph"].append({
            "@type": "VideoObject",
            "name": f"{game['full_name']} gameplay",
            "description": video["alt"],
            "thumbnailUrl": SITE + base + video["poster"],
            "contentUrl": SITE + base + video["src"],
            "uploadDate": TODAY,
            "duration": video["duration"],
        })
    return json.dumps(data, indent=2, ensure_ascii=False).replace("</", "<\\/")


HEADER = """    <a class="skip" href="#main">Skip to content</a>
    <header>
      <div class="wrap nav">
        <a class="brand" href="/" aria-label="FribbeGames home">
          <img src="/assets/fribbegames-wordmark.webp" alt="FribbeGames" width="213" height="71">
        </a>
        <button class="menu" aria-expanded="false" aria-controls="navigation">Menu ☰</button>
        <nav class="navlinks" id="navigation" aria-label="Main navigation">
          <a href="/#games" aria-current="page">Our games</a>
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
            <a href="/#games">Our games</a>
            <a href="/support.html">Support</a>
            <a href="/beta.html">Beta testing</a>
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


def related_html(game: dict) -> str:
    built = {g["home_card"]: g["slug"] for g in GAMES}
    cards = []
    for card in game["related"]:
        name, pitch, img, tags = HOME_CARDS[card]
        href = f"/games/{built[card]}/" if card in built else f"/#{card}"
        cards.append(f"""            <a class="gp-related-card" href="{href}">
              <img src="{img}" alt="" loading="lazy" width="540" height="960">
              <span class="tags">{e(tags)}</span>
              <strong>{e(name)}</strong>
              <span>{e(pitch)}</span>
            </a>""")
    return "\n".join(cards)


def render(game: dict) -> str:
    base = f"/assets/games/{game['slug']}/"
    url = page_url(game)
    play = play_url(game)
    name = e(game["name"])
    video = game["video"]

    facts = "\n".join(
        f"            <div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in game["facts"])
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
        f"""            <li><img src="{base}{f}" alt="{e(alt)}" loading="lazy" decoding="async" width="540" height="960"></li>"""
        for f, alt in game["screenshots"])
    faq = "\n".join(
        f"""          <details class="faq"{' open' if i == 0 else ''}>
            <summary>{e(q)}</summary>
            <p>{e(a)}</p>
          </details>""" for i, (q, a) in enumerate(game["faq"]))
    chips = "".join(f"<li>{e(g)}</li>" for g in game["genres"])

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
    <meta property="og:image:alt" content="{e(game['keyart_alt'])}">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="icon" type="image/png" href="/assets/favicon.png">
    <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
    <link rel="preload" as="image" href="{base}{game['hero_bg']}">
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
        <div class="gp-hero-bg" style="background-image:url('{base}{game['hero_bg']}')" aria-hidden="true"></div>
        <div class="wrap gp-hero-grid">
          <div class="gp-hero-text">
            <nav class="breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/#games">Games</a> / <span aria-current="page">{name}</span></nav>
            <div class="eyebrow">{e(game['kicker'])}</div>
            <h1>{e(game['full_name'])}</h1>
            <p class="gp-tagline">{e(game['tagline'])}</p>
            <p class="gp-intro">{e(game['intro'])}</p>
            <div class="actions">
              <a class="btn gp-play" href="{play}" target="_blank" rel="noopener noreferrer" aria-label="Get {name} on Google Play"><span class="gp-play-icon" aria-hidden="true"></span>Get it on Google Play</a>
              <a class="textlink" href="#screenshots">See screenshots ↓</a>
            </div>
            <ul class="gp-chips" aria-label="Genres">{chips}</ul>
          </div>
          <div class="gp-phone">
            <video autoplay muted loop playsinline preload="metadata" poster="{base}{video['poster']}" width="540" height="960" aria-label="{e(video['alt'])}">
              <source src="{base}{video['src']}" type="video/mp4">
            </video>
          </div>
        </div>
      </section>

      <section class="wrap gp-section" aria-labelledby="features-title">
        <div class="sectionhead">
          <div>
            <div class="eyebrow">The game</div>
            <h2 id="features-title">What you do in {name}</h2>
          </div>
          <p>Short sessions or long ones, both work. Here is what keeps the gold coming.</p>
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
          <ul class="gp-shots" tabindex="0" aria-label="{name} screenshots">
{shots}
          </ul>
        </div>
      </section>

      <section class="wrap gp-section gp-split" aria-labelledby="loop-title">
        <div>
          <div class="eyebrow">How it plays</div>
          <h2 id="loop-title">The idle loop</h2>
          <ol class="gp-loop">
{loop}
          </ol>
        </div>
        <div>
          <div class="eyebrow">Game facts</div>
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
          <p class="gp-muted">Something else? <a class="textlink" href="/support.html">Contact player support</a></p>
        </div>
        <div>
{faq}
        </div>
      </section>

      <section class="gp-cta">
        <div class="wrap gp-cta-inner">
          <img src="{base}icon.webp" alt="" width="96" height="96" loading="lazy">
          <div>
            <h2>Start your dungeon empire</h2>
            <p>{e(game['full_name'])} is free on Google Play for Android.</p>
          </div>
          <a class="btn gp-play" href="{play}" target="_blank" rel="noopener noreferrer" aria-label="Get {name} on Google Play"><span class="gp-play-icon" aria-hidden="true"></span>Get it on Google Play</a>
        </div>
      </section>

      <section class="wrap gp-section" aria-labelledby="more-title">
        <div class="sectionhead">
          <div>
            <div class="eyebrow">More from FribbeGames</div>
            <h2 id="more-title">If you like {name}</h2>
          </div>
          <a class="textlink" href="/#games">All games →</a>
        </div>
        <div class="gp-related">
{related_html(game)}
        </div>
      </section>
    </main>
{FOOTER}
  </body>
</html>
"""


def write_sitemap() -> None:
    urls = [(SITE + path, prio) for path, prio in STATIC_PAGES]
    urls[1:1] = [(page_url(g), "0.8") for g in GAMES]
    body = "".join(
        f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{prio}</priority>\n  </url>\n"
        for loc, prio in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n",
        encoding="utf-8", newline="\n")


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
        block = block.replace(f"<h3>{e(game['name'])}</h3>", f'<h3><a href="{href}">{e(game["name"])}</a></h3>', 1)
        s = s[:start] + block + s[end:]
    path.write_text(s, encoding="utf-8", newline="")


def main() -> None:
    for game in GAMES:
        out = ROOT / "games" / game["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(game), encoding="utf-8", newline="\n")
        missing = [f for f, _ in game["screenshots"]] + [game["keyart"], game["hero_bg"], "og.jpg", "icon.webp",
                                                         game["video"]["src"], game["video"]["poster"]]
        for f in missing:
            if not (ROOT / "assets" / "games" / game["slug"] / f).exists():
                raise SystemExit(f"missing asset for {game['slug']}: {f}")
        link_homepage(game)
        print("wrote", out.relative_to(ROOT))
    write_sitemap()
    print("wrote sitemap.xml")


if __name__ == "__main__":
    main()
