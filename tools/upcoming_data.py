"""Content for the pages of games that are not out yet. Same fields as game_pages_data.GAMES, built by the
same script, but without a Play button, trailer or price data: the page offers the beta test and Discord.

When a game is released: move its dict to GAMES in game_pages_data.py, add "trailer", turn on "video" if there
is a gameplay loop, put the slug in a group in build_game_pages.GROUPS (and a guide in genre_data.py if it
fits), and give the homepage card data-status="released" and a Play button.
"""
from game_pages_data import shots

PRICE = "Free, optional in-app purchases"
ADS = "Optional rewarded ads only, no forced ads"

UPCOMING: list[dict] = [
    {
        "slug": "prism-docks",
        "name": "Prism Docks",
        "full_name": "Prism Docks: Color Gate Puzzle",
        "package": "com.fribbegames.prismdocks",
        "home_card": "prism-docks",
        "seo_title": "Prism Docks – Color Block Puzzle for Android | FribbeGames",
        "meta_description": (
            "Prism Docks is an upcoming color block puzzle for Android. Slide crystal cargo out through matching "
            "gates in 250 levels, with a new daily puzzle."),
        "kicker": "Color block puzzle · Coming to Android",
        "tagline": "Every crystal has a way out. The trick is who goes first.",
        "intro": (
            "Prism Docks is a sliding block puzzle set in an Art Deco harbor at dusk. Drag the crystal cargo across "
            "the dock and out through the gate with the same color and symbol, before the harbor clock runs out."),
        "genres": ["Color block puzzle", "Sliding blocks", "Daily puzzle", "One thumb"],
        "accent": "#e8b878", "glow": "#0f5a58",
        "features_h": "Simple to slide, tricky to sort out",
        "shots_h": "Ten chapters along the waterfront",
        "features_intro": "The first chapter teaches the basics. After that the harbor starts to play tricks on you.",
        "features": [
            ("The whole block has to fit",
             "A gate only takes cargo of its own color, and only if the opening is wide enough. L-shaped blocks need "
             "room to turn, so you often have to clear a corner first."),
            ("Chains and lantern gates",
             "Chained cargo stays put until every block with a key has left. Lantern gates are shut until enough "
             "cargo has sailed, and the number on the gate counts down."),
            ("Currents and dye pools",
             "A current only lets cargo through one way. A dye pool changes the color of a block that slides "
             "over it, and with that the gate it needs."),
            ("A clock and three medals",
             "The clock starts when you pick up the first block and stops when you pause. The more time you have "
             "left, the better the medal: bronze, silver or gold."),
            ("Daily Cargo",
             "One extra board a day, the same for every player. It costs no lives, earns you a hint and keeps "
             "your streak going."),
            ("Help when you are stuck",
             "Undo as much as you like, or ask for a hint and the game works out a next move from where you "
             "are. Every level can be solved."),
        ],
        "video": {"alt": "Prism Docks gameplay: sliding crystal blocks out through gates of the same color on three levels",
                  "duration": "PT14S"},
        "hero_alt": "Prism Docks key art with glowing crystal cargo in an Art Deco harbor",
        "screenshots": shots(
            ("route-the-cargo", "A late board with a chained block, a key and crystal cargo around a dye pool"),
            ("match-the-gate", "A wide purple block on its way to the gate with the same symbol"),
            ("lantern-gates", "Lantern gates with numbers, and a current running across the board"),
            ("250-puzzles", "The level list for the Lantern Quay chapter with medals on the cleared levels"),
            ("dye-pools", "Cargo on a tall board with dye pools that change its color"),
            ("beat-the-clock", "A board with 18 seconds left on the harbor clock"),
            ("daily-cargo", "The Daily Cargo window with a five-day streak"),
        ),
        "facts": [
            ("Genre", "Color block puzzle"), ("Platform", "Android phones"), ("Status", "In development"),
            ("Price", PRICE), ("Ads", ADS), ("Offline", "Yes, plays offline"),
            ("Levels", "250, plus a daily puzzle"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("When does Prism Docks come out?",
             "There is no release date yet. Follow the FribbeGames Discord for news. This page gets a Google Play link "
             "when the game is out."),
            ("Does Prism Docks have lives?",
             "Yes, five, and they refill on their own. You only lose one when the clock runs out. The first chapter, "
             "levels you have already cleared and the Daily Cargo never cost a life."),
            ("Will Prism Docks be free?",
             "Yes. It will be free, with optional purchases such as removing ads. Videos are only shown when you "
             "choose a bonus, such as 30 extra seconds or a hint."),
            ("Can I play it before release?",
             "You can apply to the FribbeGames beta test. Testers get new games early and tell us what to fix."),
        ],
        "cta": "Want to open the harbor early?",
        "related": ["quarrygrid", "rune-razzle", "ponderwick"],
    },
    {
        "slug": "lantern-alley",
        "name": "Lantern Alley",
        "full_name": "Lantern Alley: Street Food Market",
        "package": "com.fribbegames.lanternalley",
        "home_card": "lantern-alley",
        "seo_title": "Lantern Alley – Cooking Game for Android | FribbeGames",
        "meta_description": (
            "Lantern Alley is an upcoming cooking game for Android. Run six street food stalls, serve round little "
            "guests and light up a night market."),
        "kicker": "Cozy cooking game · Coming to Android",
        "tagline": "Keep an eye on the skewers. The guy in the red hat has been waiting a while.",
        "intro": (
            "Lantern Alley is a cooking game about running a night market. You start with one charcoal grill in a dark "
            "alley. Cook, serve and save up, and the street slowly fills with stalls, lanterns and hungry visitors."),
        "genres": ["Cooking game", "Time management", "Cozy", "Night market"],
        "accent": "#ffb35c", "glow": "#4b2f6e",
        "features_h": "Six stalls, six ways to burn dinner",
        "shots_h": "An evening in the alley",
        "features_intro": "A shift takes a minute or two. Every stall cooks in its own way, so a new one means new habits.",
        "features": [
            ("Grill, wok and steamer",
             "Skewers burn if you forget them. Noodles scorch unless you keep tossing the wok. One dumpling basket "
             "makes three portions, and the last ones get cold if nobody is there to eat them."),
            ("Crepes, bao and tea",
             "Flip the crepe at the right moment for a bigger tip, pleat each bao shut with quick taps, and pour "
             "the tea before it turns bitter."),
            ("Guests with opinions",
             "Everyone shows what they want and how long they will wait. VIPs pay more and wait less, and now "
             "and then a food critic stops by."),
            ("Evenings that go wrong",
             "Rush hour, a rain shower or a burner that gives up. Each of the 90 shifts has up to three stars, and one "
             "is enough to open the next."),
            ("An alley that grows",
             "Spend your coins on better kitchens, or on lanterns, tables, plants, a neon sign and a street musician. "
             "You see all of it in the street."),
            ("Festivals and a recipe book",
             "Five festivals a year bring snow, petals or fireflies and a lantern color of their own. Every new dish "
             "you serve goes into a book of 39 recipes."),
        ],
        "video": {"alt": "Lantern Alley gameplay: cooking skewers, noodles, crepes, bao, tea and dumplings for guests at the counter",
                  "duration": "PT14S"},
        "hero_alt": "Lantern Alley key art with a night market stall under glowing paper lanterns",
        "screenshots": shots(
            ("title", "The title screen with guests gathering around a stall at night"),
            ("alley", "The Lucky Wok stall in the alley, with its stars and the next shift"),
            ("grill", "Skewers on the charcoal grill while three guests wait to order"),
            ("wok", "Tossing noodles for three guests at the Lucky Wok"),
            ("crepe", "A perfect crepe flip at the Moonbatter stall"),
            ("menu", "Tonight's menu before a shift: noodles, rice and a VIP warning"),
            ("results", "A finished shift with three stars, tips and the best combo"),
            ("decor", "Decorations for the alley, such as paper lanterns, a neon sign and a street musician"),
        ),
        "facts": [
            ("Genre", "Cooking and time management"), ("Platform", "Android phones"), ("Status", "In development"),
            ("Price", PRICE), ("Ads", ADS), ("Offline", "Yes, plays offline"),
            ("Shift length", "1 to 2 minutes"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("When does Lantern Alley come out?",
             "There is no release date yet. Follow the FribbeGames Discord for news. This page gets a Google Play link "
             "when the game is out."),
            ("Is Lantern Alley stressful?",
             "It can get busy, since guests do not wait forever. But shifts are short, one star is enough to move on, "
             "and you can upgrade your kitchen and try again."),
            ("Will Lantern Alley be free?",
             "Yes. It will be free, with optional purchases such as removing ads. Videos are only shown when you "
             "choose a bonus, such as double tips or 20 extra seconds."),
            ("Can I play it before release?",
             "You can apply to the FribbeGames beta test. Testers get new games early and tell us what to fix."),
        ],
        "cta": "Want to work the first shift?",
        "related": ["purrhaven", "moon-bakery", "sugar-swarm"],
    },
]
