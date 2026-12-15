"""Player guides, one per game, built into games/<slug>/guide/ by build_game_pages.py.

Every number here comes from the game's own code on its live branch, never from memory. When a game
is rebalanced, check these numbers again. Delvenomics: `scripts/delvenomics.gd` (DUNGEONS, ROUTE_LEVELS,
prestige and shop functions), `scripts/bosses.gd` and the shop texts in `scripts/main.gd`; checked
against `main` (v1.1.0) on 2026-12-15.

Blocks: ("p", text), ("ul", [items]), ("ol", [items]), ("tip", text), ("table", [headers], [[cells]]).
"""

GUIDES: dict[str, dict] = {
    "delvenomics": {
        "seo_title": "Delvenomics Guide – Tips, Prestige & Bosses | FribbeGames",
        "meta_description": (
            "Delvenomics tips for faster gold: when to hire managers, how shortcuts work, when to "
            "prestige, which dungeons need prestiges and how to beat every boss."),
        "h1": "Delvenomics guide: tips for faster gold",
        "intro": (
            "New to Delvenomics: Idle Dungeon, or stuck before your next prestige? This guide explains how "
            "income grows, when managers and research pay off, how prestige and Soul Coins work, which "
            "dungeons need prestiges and what it takes to beat each boss. All numbers come straight from the "
            "game."),
        "updated": "December 2026",
        "sections": [
            {"id": "start", "title": "Your first half hour", "blocks": [
                ("ol", [
                    "Send heroes into the Rat Cellar and collect the gold they bring back. Finish the four "
                    "starter tasks (5 expeditions, your first manager, Rat Cellar level 10 and discovering the "
                    "Goblin Tunnels) for 100, 150, 300 and 500 bonus gold.",
                    "Hire the Rat Cellar manager as soon as you have 100 gold. A manager repeats expeditions "
                    "on its own and keeps earning while the game is closed.",
                    "Level the Rat Cellar to 25. That is the first dungeon shortcut, and it halves the "
                    "expedition time, so the dungeon earns twice as much per minute.",
                    "Buy Guild Research once you have 3,000 gold. Every level adds +20% to all dungeon "
                    "payouts. The next level costs four times as much, up to 20 levels.",
                    "Discover the Goblin Tunnels at 2,800 gold, hire its manager (5,600 gold) and repeat.",
                ]),
            ]},
            {"id": "income", "title": "How income grows", "blocks": [
                ("p", "Three things decide how much gold a dungeon makes: its level, its shortcuts and its "
                      "multipliers."),
                ("ul", [
                    "Level: payouts grow with every level. Each level costs 22% more than the last.",
                    "Level bonus: levels 25, 50, 75 and 100 each add +25% to the payout, so a dungeon at level "
                    "100 pays double per level.",
                    "Dungeon shortcuts: at levels 25, 50, 100, 150, 200, 300, 400, 500, 600, 800 and 1,000 the "
                    "expedition time halves. Shortcuts are free and unlock on their own.",
                    "Multipliers: Guild Research, Soul Coins, Relics, boss trophies and shop boosts all "
                    "multiply every payout.",
                ]),
                ("tip", "Before you spread gold over many dungeons, push one dungeon to its next shortcut "
                        "level. Halving the expedition time doubles that dungeon's income, which is usually "
                        "the best buy on the screen. The x10, x50 and Max buttons show the cost of a whole "
                        "batch."),
            ]},
            {"id": "managers", "title": "Managers and offline gold", "blocks": [
                ("p", "Without a manager an expedition stops after one run and pauses when you leave. With a "
                      "manager the dungeon runs non-stop, also while the game is closed, for up to 6 hours "
                      "(12 hours with the Expanded Camp)."),
                ("table", ["Dungeon", "Discover", "Manager"], [
                    ["Rat Cellar", "Free", "100"],
                    ["Goblin Tunnels", "2,800", "5,600"],
                    ["Haunted Library", "20,000", "32,000"],
                    ["Crystal Caverns", "144,000", "200,000"],
                    ["Dragon Keep", "1.2M", "1.44M"],
                    ["Sunken Temple", "9.6M", "12M"],
                    ["Frost Citadel", "80M", "96M"],
                ]),
                ("tip", "Hire a manager before you leave the game for a while. Only managed dungeons earn "
                        "offline gold."),
            ]},
            {"id": "prestige", "title": "When to prestige", "blocks": [
                ("p", "A prestige resets your world for Soul Coins. You lose this run's gold, dungeon levels, "
                      "managers, shortcuts, research and temporary boosts. You keep Credits, Soul Coins and "
                      "talents, permanent shop boosts, Relics, the Expanded Camp, boss trophies and their loot "
                      "bonuses."),
                ("ul", [
                    "Your first prestige needs 1 billion gold earned in one run and pays 100 Soul Coins.",
                    "After that, a run needs at least three times all the prestige gold you have earned "
                    "before. Your Soul Coins always follow the total, so a bigger run pays more coins.",
                    "Every unspent Soul Coin adds +0.2% income. 100 coins give +20%, 1,000 coins give +200%.",
                    "The prestige screen shows how much your income would grow before you confirm.",
                ]),
                ("tip", "Soul Coins grow slower than gold: doubling all your prestige gold adds only about a "
                        "fifth more Soul Coins. Reset when new levels start to take a long time, not as late as possible."),
            ]},
            {"id": "talents", "title": "Soul Talents", "blocks": [
                ("p", "Soul Coins can also buy three permanent talents. Each level costs 1.6 times the one "
                      "before."),
                ("table", ["Talent", "Effect per level", "Max", "First level"], [
                    ["Soul Treasury", "+10% income", "10", "50 coins"],
                    ["Founder's Purse", "+250 starting gold after a reset", "5", "40 coins"],
                    ["Manager's Pact", "Managers cost 5% less", "6", "60 coins"],
                ]),
                ("tip", "A spent coin stops adding its +0.2% income. Founder's Purse and Manager's Pact make "
                        "the start of every new run quicker; for pure income, leave coins unspent."),
            ]},
            {"id": "dungeons", "title": "All 19 dungeons", "blocks": [
                ("p", "The first seven dungeons can be discovered with gold alone. The rest also need a number "
                      "of prestiges, and the deepest ones open far into the game."),
                ("table", ["Dungeon", "Hero", "Prestiges needed"], [
                    ["Rat Cellar", "Rookie Scout", "0"],
                    ["Goblin Tunnels", "Iron Vanguard", "0"],
                    ["Haunted Library", "Rune Scholar", "0"],
                    ["Crystal Caverns", "Crystal Ranger", "0"],
                    ["Dragon Keep", "Dragon Knight", "0"],
                    ["Sunken Temple", "Tide Warden", "0"],
                    ["Frost Citadel", "Winter Paladin", "0"],
                    ["Ashen Foundry", "Ember Sentinel", "1"],
                    ["Moonlit Necropolis", "Grave Whisperer", "2"],
                    ["Stormspire", "Thunder Valkyrie", "3"],
                    ["Astral Labyrinth", "Star Weaver", "4"],
                    ["The Endless Abyss", "Void Champion", "5"],
                    ["Clockwork Sanctum", "Chrono Artificer", "5"],
                    ["Eclipse Throne", "Dawnbringer", "5"],
                    ["Amber Hive", "Honey Warden", "7"],
                    ["Mirage Bazaar", "Dune Trader", "9"],
                    ["Thornroot Maze", "Bramble Warden", "11"],
                    ["Skyship Harbor", "Cloud Captain", "13"],
                    ["Primordial Core", "Worldsmith", "15"],
                ]),
            ]},
            {"id": "bosses", "title": "How to beat the bosses", "blocks": [
                ("p", "Every dungeon has a boss, from the Rat King in the Rat Cellar upwards. Boss fights cost "
                      "nothing and last 60 seconds. Your power depends on the dungeon's level compared with "
                      "the rank's requirement, and every Guild Research level adds +4% boss power. A Recon "
                      "Report adds another +10% to one fight."),
                ("table", ["Rank", "Opens at level", "Level to win without research"], [
                    ["Bronze", "100", "about 112"],
                    ["Silver", "200", "about 237"],
                    ["Gold", "300", "about 374"],
                    ["Diamond", "500", "about 652"],
                ]),
                ("p", "Each rank you win gives that dungeon +5% loot for good, up to +20% at Diamond. Boss "
                      "trophies and their bonuses survive every prestige."),
                ("tip", "Buy a few Guild Research levels before a boss fight. With 10 research levels you "
                        "can win Bronze right at level 100."),
            ]},
            {"id": "credits", "title": "Credits and what to buy", "blocks": [
                ("p", "Credits are the shop currency. You earn them for free from gold milestones (2 to 10 "
                      "Credits each), the daily gift, daily tasks, long-term milestones such as prestiges and "
                      "discovered dungeons, and optional rewarded videos (up to 6 a day, for Credits, a short loot "
                      "boost or gold)."),
                ("table", ["Item", "Effect", "Credits"], [
                    ["Expanded Camp", "Offline earnings up to 12 hours instead of 6", "120"],
                    ["Ancient Relic", "+15% income per level, 5 levels", "100, 180, 324, 584, 1,050"],
                    ["Dungeon Fortune", "Permanent 1.5x loot", "600"],
                    ["Swift Expeditions", "Permanent 1.5x speed", "750"],
                    ["Overdrive", "2x loot for 10 minutes", "20"],
                    ["Haste", "1.5x speed for 10 minutes", "25"],
                    ["Gold Rush", "2.5x loot for 5 minutes", "30"],
                ]),
                ("tip", "Permanent items, Relics and the Camp survive every prestige, so they are worth more "
                        "than short boosts. Gold Rush and Haste together give 3.75x income for five minutes, "
                        "handy right before a prestige."),
            ]},
        ],
        "faq": [
            ("What is the fastest way to get gold early in Delvenomics?",
             "Hire the Rat Cellar manager at 100 gold, push dungeons to their next shortcut level (25, 50, "
             "100 and so on), and buy Guild Research from 3,000 gold. Each shortcut halves the expedition "
             "time and each research level adds +20% to every payout."),
            ("When should I prestige in Delvenomics?",
             "Your first prestige opens at 1 billion gold in one run. After that each run needs three times "
             "all earlier prestige gold. Reset when new levels start to take a long time; waiting much longer "
             "only adds a few more Soul Coins."),
            ("How do I unlock the Primordial Core?",
             "The Primordial Core is the 19th dungeon. It needs 15 prestiges and the gold to discover it, "
             "after the Skyship Harbor."),
            ("Do boss bonuses reset when I prestige?",
             "No. Boss trophies and their +5% loot bonuses per rank are kept through every prestige."),
            ("How long do managers earn offline?",
             "Up to 6 hours, or 12 hours with the Expanded Camp from the shop."),
        ],
    },
}
