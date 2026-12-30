"""Content for the genre guides (games/<slug>/index.html): hand-written pages that help a player pick a game.
Built by build_game_pages.py.

Keep these few and useful. A genre page earns its place when it compares at least four games and says something
the game pages don't (what sets them apart, who each one is for). Never spin near-copies of one page for other
keywords: Google treats those as doorway pages. Numbers must match the game (sources: each game's CLAUDE.md).

Fields: slug, nav (short name for links), seo_title, meta_description, kicker, h1, intro, table (heads, rows of
(game slug, cell, ...)), table_h, table_note, picks_h, picks (game slug, heading, text), sections (title,
paragraphs), faq, og (slug of the game whose share image is used), upcoming (slugs), group (hub group id).
"""

GENRES: list[dict] = [
    {
        "slug": "offline-idle-games",
        "nav": "Offline idle games",
        "group": "idle",
        "og": "moon-bakery",
        "seo_title": "Offline Idle Games for Android: 8 to Choose From | FribbeGames",
        "meta_description": (
            "Eight free idle games for Android that keep earning while you are away. Compare theme, pace and "
            "offline hours, from dungeons and bakeries to space stations."),
        "kicker": "Idle and tycoon guide",
        "h1": "Offline idle games for Android",
        "intro": (
            "We make eight idle games, and all of them keep working when you put the phone away. They are not "
            "eight versions of the same thing, though. Some are about automation, one is a village where the layout "
            "matters and two are really about a hero. Here is how they differ and which one to start with."),
        "table_h": "The eight games side by side",
        "table_heads": ["Game", "You build", "Keeps earning for", "Best if you like"],
        "table": [
            ("delvenomics", "A dungeon business", "Up to 6 hours at first", "Managers and big numbers"),
            ("moon-bakery", "A cookie bakery in space", "Up to 8 hours at first", "Tapping and silly humor"),
            ("lumen-grove", "A glowing garden", "Up to 8 hours at first", "Calm and pretty"),
            ("cinderquay", "A mining harbor", "Up to 6 hours at first", "Chains of production"),
            ("orbit-station", "A space station", "Up to 4 hours at first", "Balancing resources"),
            ("cragroost", "A cliff village", "Up to 2 hours at first", "Planning a layout"),
            ("oathdelver", "A hero", "Up to 6 hours at first", "Loot and builds"),
            ("claywake", "A clay golem", "Up to 8 hours at first", "Collecting parts"),
        ],
        "table_note": "The hours are where you begin. In all eight games you can make the time away longer with upgrades.",
        "picks_h": "Which one should you play?",
        "picks": [
            ("delvenomics", "Start here for a classic idle tycoon",
             "Nineteen dungeons, each with a manager to hire, a boss to beat and levels up to 1,000. If you want "
             "to unlock, automate and prestige in that order, this is the purest one we make."),
            ("moon-bakery", "For two minutes at a time",
             "The Moon Oven likes to be tapped, and golden comets reward you for looking at the screen. Between "
             "visits the Space Mice do the baking. The lightest of the eight."),
            ("lumen-grove", "To wind down with",
             "Nothing attacks you and there is no hurry. You harvest light, send spirits on journeys "
             "and watch the island fill up. Good last thing in the evening."),
            ("cinderquay", "For people who hunt bottlenecks",
             "Ore has to be dug, shipped, smelted, crafted and sold, and there is always one step holding the "
             "rest back. Finding it is the game. Market tides add a reason to wait before you sell."),
            ("orbit-station", "When you like to keep things in balance",
             "Energy, food and ore pull in different directions, so a new module is never just an upgrade. "
             "Research opens more modules and a warp takes you to the next star system."),
            ("cragroost", "Where it matters what stands next to what",
             "Buildings have neighbours they like and neighbours they don't, and workers need the lift to get "
             "home. It has the shortest time away of the eight, and the most to think about when you are there."),
            ("oathdelver", "An idle RPG with hard choices",
             "Your hero fights without help. You choose the class, the gear and which oaths to swear, and an "
             "oath makes the fight harder on purpose in exchange for a better next run."),
            ("claywake", "For collectors",
             "Each firing of the kiln gives you a part you can see on the golem at once. Matching clays have "
             "their own bonuses, so the strongest single part isn't always the right one."),
        ],
        "sections": [
            ("What offline means here",
             ["Two things get called offline in idle games. The first is that the game earns while it is closed. "
              "All eight do that, up to the limit in the table, and show you what you made when you return.",
              "The second is that the game runs without a connection. The games are played and saved on your phone, "
              "with no account to create. You do need a connection for the extras: rewarded videos, purchases, "
              "cloud backup, and the league and fleets in Cinderquay."]),
            ("How the ads work",
             ["None of these games shows an ad between screens or when you open it. A video plays when you tap a "
              "button that offers a bonus, and you can play on without ever doing so."]),
        ],
        "faq": [
            ("Which idle game earns the longest while closed?",
             "Moon Bakery, Lumen Grove and Claywake all start at 8 hours. Delvenomics, Cinderquay and Oathdelver "
             "start at 6, Orbit Station at 4 and Cragroost at 2. Upgrades extend all of them."),
            ("Are these idle games free?",
             "Yes, all eight are free on Google Play, with optional in-app purchases and optional rewarded videos."),
            ("Do I lose progress if I don't play for a week?",
             "No. Earning stops at the offline limit, but nothing you have built is taken away."),
            ("Are they available on iPhone?",
             "No. FribbeGames makes games for Android only."),
        ],
        "upcoming": [],
    },
    {
        "slug": "cozy-puzzle-games",
        "nav": "Cozy puzzle games",
        "group": "puzzle",
        "og": "ponderwick",
        "seo_title": "Cozy Puzzle Games for Android Without Forced Ads | FribbeGames",
        "meta_description": (
            "Six free cozy puzzle games for Android: daily logic puzzles, match 3, stone blocks, conveyor routes, "
            "color by number and a cat café. See which one fits your mood."),
        "kicker": "Puzzle and relaxing guide",
        "h1": "Cozy puzzle games for Android",
        "intro": (
            "Cozy can mean a puzzle that makes you think in peace, or something for your hands while your mind "
            "is elsewhere. We make both kinds. These six games have little in common except the mood, and that no "
            "ad will ever interrupt you between puzzles."),
        "table_h": "Six games, six moods",
        "table_heads": ["Game", "What you do", "How hard you think", "How much there is"],
        "table": [
            ("ponderwick", "Solve logic and word puzzles", "A lot, for a short while", "7 new puzzles a day"),
            ("cratewhirl", "Draw conveyor routes", "A lot", "180 shifts and daily routes"),
            ("quarrygrid", "Fit stone blocks on a grid", "Some", "Endless runs and 50 expeditions"),
            ("rune-razzle", "Match runes", "Some", "1,000 levels"),
            ("purrhaven", "Merge treats for guests", "A little", "80 recipes and 24 cats"),
            ("tintwell", "Color by number", "Hardly at all", "90+ pictures and your own photos"),
        ],
        "table_note": "Ordered from the most thinking to the least.",
        "picks_h": "Pick by mood",
        "picks": [
            ("ponderwick", "A small ritual every day",
             "Seven short puzzles that are the same for everybody, so you can compare with a friend. You never "
             "have to guess: each logic puzzle has one solution you can reason your way to."),
            ("cratewhirl", "Something to chew on",
             "Every parcel must reach the right truck. Getting there is one puzzle, and getting there with fewer "
             "belts is another. Best when you have ten minutes and want to feel clever at the end."),
            ("quarrygrid", "One more stone",
             "Fit cut stones on a 9x9 grid and break rows, columns and boxes. Your run is saved after every move, "
             "and the fossils you dig up end up in your own museum."),
            ("rune-razzle", "Match 3 without the clock",
             "Swap, watch the cascade fall and take as long as you like before the next move. It plays offline, "
             "so it also works on a train or a plane."),
            ("purrhaven", "Cats, coffee and decorating",
             "Merge ingredients into recipes, serve your guests and spend the earnings on the café. Making "
             "ingredients uses energy that comes back by itself, which makes it a game for short visits rather than long sittings."),
            ("tintwell", "For tired evenings",
             "Pick a color, tap the matching numbers and watch the picture appear. You can color classic "
             "paintings or turn a photo of your own into a page. The photo never leaves your phone."),
        ],
        "sections": [
            ("What we leave out",
             ["There are no ads between levels in any of these games. Videos are there if you want an extra hint or "
              "a bonus, and they only start when you tap the button."]),
        ],
        "faq": [
            ("Which one is the most relaxing?",
             "Tintwell. There is nothing to fail, and a picture is saved as you go, so you can stop at any time."),
            ("Which one is best for a daily habit?",
             "Ponderwick. It has a new set of seven puzzles every day, and the last seven days stay free in the "
             "archive if you miss one."),
            ("Can I play them offline?",
             "Rune Razzle has all its levels available offline. Leaderboards, cloud backup and rewarded videos "
             "need a connection in every game."),
            ("Do the puzzles get harder?",
             "Yes, in Cratewhirl and Rune Razzle, which add new pieces as you go. In Ponderwick you choose Easy, "
             "Medium or Hard in free play."),
        ],
        "upcoming": [],
    },
]
