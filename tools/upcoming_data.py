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
        "slug": "whirlmaul",
        "name": "Whirlmaul",
        "full_name": "Whirlmaul: Hammer Arena",
        "package": "com.fribbegames.whirlmaul",
        "home_card": "whirlmaul",
        "seo_title": "Whirlmaul – Hammer Arena Roguelite for Android | FribbeGames",
        "meta_description": (
            "Whirlmaul is an upcoming arena roguelite for Android. Swing a heavy hammer on a chain, smash bug "
            "swarms and build a wilder weapon every run."),
        "kicker": "Arena roguelite · Coming to Android",
        "tagline": "You never throw a punch. The hammer on your chain does all of it.",
        "intro": (
            "Whirlmaul is an arena survival roguelite played with one thumb. You are a tiny smith in a forge full "
            "of bugs, dragging a heavy hammer on a chain. Circle, stop short and whip it back around: the faster "
            "it flies, the harder it hits."),
        "genres": ["Roguelite", "Arena survival", "Action", "One thumb"],
        "accent": "#ff9a4d", "glow": "#8a3414",
        "features_h": "One hammer, one chain, a lot of bugs",
        "shots_h": "From the forge floor to the Magma Core",
        "features_intro": "A run is one arena and takes a few minutes. What you bring home makes the next one easier.",
        "features": [
            ("A weapon with real swing",
             "Drag anywhere and the smith moves with your thumb. The hammer trails behind on its chain, so you "
             "build speed by circling and turning. A slow hammer only pushes."),
            ("Ten waves and a boss",
             "Each arena holds ten waves, with a mini boss half way and a big one at the end. Beat it and the "
             "next arena opens. They keep coming, and they keep getting tougher."),
            ("Six worlds that fight back",
             "Fire vents, slippery ice, mud, crystal pillars and lava pools can hurt you, or do the work for you "
             "if you knock the swarm into them."),
            ("Pick one of three",
             "After every wave you choose an upgrade: a second hammer, a longer chain, a trail of embers, "
             "freezing hits, bursting foes and more."),
            ("Hammer heads and the Forge",
             "Spend scrap on permanent talents and on new heads for your maul. The Sledge hits like a landslide, "
             "the Razor Head looks for critical hits, and some heads are won in the arenas."),
            ("The Daily Forge",
             "One extra challenge a day, the same for every player: a world and a twist, such as giant bugs or "
             "a much bigger swarm."),
        ],
        "video": None,
        "phone_alt": "Whirlmaul gameplay: a tiny smith swinging a hammer on a chain through a swarm of bugs in a stone arena",
        "hero_alt": "Whirlmaul key art with a small smith and a hammer on a chain",
        "screenshots": shots(
            ("swing", "Swinging the hammer through beetles and shells in the Frost Mine"),
            ("lava", "Knocking the swarm into lava pools in the Magma Core"),
            ("boss", "Fighting the winged boss of the Ash Caverns between fire vents"),
            ("upgrades", "Choosing one of three upgrades after a wave: Twin Maul, Ember Trail or Quake"),
            ("crystal", "An 11 combo between crystal pillars in the Crystal Deep"),
            ("heads", "Hammer heads such as the Sledge, the Razor Head and the Rime Head"),
            ("daily", "The menu with the arena picker and the Daily Forge challenge"),
        ),
        "facts": [
            ("Genre", "Arena survival roguelite"), ("Platform", "Android phones"), ("Status", "In development"),
            ("Price", PRICE), ("Ads", ADS), ("Offline", "Yes, plays offline"),
            ("Run length", "A few minutes"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("When does Whirlmaul come out?",
             "There is no release date yet. Follow the FribbeGames Discord for news. This page gets a Google Play link "
             "when the game is out."),
            ("How do you control the hammer?",
             "You don't, at least not directly. You move the smith with one thumb and the hammer follows on its "
             "chain. Circling builds speed and stopping short whips it around."),
            ("Will Whirlmaul be free?",
             "Yes. It will be free, with a one-time purchase that removes ads. Videos are only shown when you "
             "choose a bonus, such as a revive or double scrap."),
            ("Can I play it before release?",
             "You can apply to the FribbeGames beta test. Testers get new games early and tell us what to fix."),
        ],
        "cta": "Want to swing first?",
        "related": ["boltglide", "gold-rush", "sugar-swarm"],
    },
    {
        "slug": "quarrygrid",
        "name": "Quarrygrid",
        "full_name": "Quarrygrid: Stone Block Puzzle",
        "package": "com.fribbegames.quarrygrid",
        "home_card": "quarrygrid",
        "seo_title": "Quarrygrid – Stone Block Puzzle for Android | FribbeGames",
        "meta_description": (
            "Quarrygrid is an upcoming stone block puzzle for Android. Fill a 9x9 quarry, dig up 37 fossils, "
            "rebuild giant skeletons and play 50 expeditions."),
        "kicker": "Stone block puzzle · Coming to Android",
        "tagline": "Every row you break brings you a little closer to the giant underneath.",
        "intro": (
            "Quarrygrid is a calm block puzzle set in a stone quarry at dusk. You get three cut stones at a time "
            "and drag them onto a 9x9 grid. Fill a row, a column or a 3x3 box and it breaks apart, sometimes with "
            "a fossil in the rubble."),
        "genres": ["Block puzzle", "Relaxing", "Collecting", "No timers"],
        "accent": "#f0c070", "glow": "#6e4a26",
        "features_h": "Fit the stones, then see what was buried",
        "shots_h": "The quarry, the museum and the way down",
        "features_intro": "No clock and no rush. Your run is saved after every move, so you can put it down at any time.",
        "features": [
            ("Three ways to clear",
             "Rows, columns and 3x3 boxes all count. Line up two or three at once and keep clearing within a few "
             "moves to raise your combo."),
            ("Stones with something inside",
             "Gold veins pay for tools, crystals double a clear and blasting charges take the neighbouring "
             "stones with them."),
            ("A museum to fill",
             "There are 37 fossils in eight sets. Find every piece of a set and the skeleton stands complete in "
             "your museum."),
            ("50 expeditions",
             "Short levels in five regions, each with a goal, a limited number of stones and three stars to "
             "earn. Losing one costs nothing."),
            ("Watch for the crack",
             "Later in a run, rock starts to fall. A glowing crack shows where the next one lands, and you can "
             "stop it by filling the spot first."),
            ("The Daily Quarry",
             "One board a day with the same rubble and the same stones for everyone, a target to beat and an "
             "online leaderboard."),
        ],
        "video": None,
        "phone_alt": "Quarrygrid gameplay: cut stones on a 9x9 grid with gold veins, a crystal and a glowing crack",
        "hero_alt": "Quarrygrid key art with cut stone blocks in a quarry",
        "screenshots": shots(
            ("clear", "Clearing a row of cut stone for a x4 combo"),
            ("blast", "A blasting charge opening the rock around a buried fossil"),
            ("expeditions", "The expedition map with the Old Terrace and Rockfall Slope regions"),
            ("museum", "The museum with the complete Thunder Jaw skeleton"),
            ("combo", "Lining up a row and a box while a rock is about to fall"),
            ("deep", "Digging up a jaw skull in the Deep Cut"),
            ("daily", "The Daily Quarry, the same board for every player"),
            ("stones", "Stone themes such as Slate, Granite, Marble and Malachite"),
        ),
        "facts": [
            ("Genre", "Block puzzle"), ("Platform", "Android phones"), ("Status", "In development"),
            ("Price", PRICE), ("Ads", ADS), ("Timers", "None"),
            ("Offline", "Yes, only the leaderboard needs a connection"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Is Quarrygrid out yet?",
             "Not yet. It is in development and has no release date. Join the Discord or the beta test to hear "
             "when it is ready."),
            ("How is it different from other block puzzles?",
             "You clear 3x3 boxes as well as rows and columns, stones can carry gold, crystals or charges, and "
             "clears dig up fossils that become skeletons in your museum. There are also 50 levels with their own "
             "goals next to the endless run."),
            ("Is there a time limit?",
             "No. There are no timers in the runs or in the expeditions. A run ends when none of your stones fits."),
            ("Can I rotate the stones?",
             "Not freely. The Turn tool gives a stone a quarter turn, and you buy tools with the gold you break "
             "out of the rock."),
        ],
        "cta": "Help us dig before release",
        "related": ["ponderwick", "rune-razzle", "cratewhirl"],
    },
    {
        "slug": "windcairn",
        "name": "Windcairn",
        "full_name": "Windcairn: Stone Stacking Game",
        "package": "com.fribbegames.windcairn",
        "home_card": "windcairn",
        "seo_title": "Windcairn – Stone Stacking Game for Android | FribbeGames",
        "meta_description": (
            "Windcairn is an upcoming stone stacking game for Android. Balance odd rocks on windy summits, read "
            "the gusts and see how tall your cairn can stand."),
        "kicker": "Stone stacking game · Coming to Android",
        "tagline": "Flat side down, one eye on the flag, and don't breathe on it.",
        "intro": (
            "Windcairn is a physics stacking game about building a cairn on a mountain top. No two stones are "
            "quite alike, and each one has real weight. Drop it where it swings or drag to aim, turn it to find "
            "the flattest side and hope the wind stays kind."),
        "genres": ["Stacking", "Physics", "Balance", "Casual"],
        "accent": "#f0c869", "glow": "#3d4f8c",
        "features_h": "Odd stones, real weight, bad weather",
        "shots_h": "Lightning, snow and one stubborn gull",
        "features_intro": "Runs are short. The one where everything holds is the one you remember.",
        "features": [
            ("Stones that behave like stones",
             "Slate lies flat, granite presses down, pumice hardly weighs a thing and ice slides. Learn what you "
             "are holding before you let go."),
            ("Wind you can read",
             "The grass bends and the flag streams before each gust. Wait it out, or hurry and "
             "hope the stone settles in time."),
            ("Seven summits",
             "Build on a grassy knoll, an icy ridge, a narrow spire, a chalk stack in the sea and a red mesa. Two "
             "more summits come with an optional pack."),
            ("Trouble with fair warning",
             "Snow loads one side of the cairn, a gull lands on your top stone, sand hides your aim. Each summit "
             "has its own kind, and you always see it coming."),
            ("A trail journal",
             "58 goals across the summits, from a certain height to a row of perfect landings. Finished goals "
             "open new summits and new sets of stones."),
            ("The Daily Cairn",
             "One summit a day where every player gets the same stones and the same gusts, and a streak to keep."),
        ],
        "video": None,
        "phone_alt": "Windcairn gameplay: a cairn of odd-shaped stones balanced on a grassy summit at night, 4.1 metres high",
        "hero_alt": "Windcairn key art with a stone cairn on a windy summit",
        "screenshots": shots(
            ("storm", "Lightning strikes the highest stone of a 5.5 metre cairn"),
            ("gull", "A gull sitting on the top stone on the sea stack"),
            ("snow", "Snow tips a tall cairn on the icy ridge"),
            ("journal", "The trail journal with 58 goals"),
            ("desert", "Stacking striped stones on the red mesa in blowing sand"),
            ("stones", "Stone sets such as Quartz Vein, Fossil Bed and Geode Heart"),
            ("whirl", "A dust whirl climbing the cairn at dusk"),
        ),
        "facts": [
            ("Genre", "Physics stacking game"), ("Platform", "Android phones"), ("Status", "In development"),
            ("Price", PRICE), ("Ads", ADS), ("Offline", "Yes, plays offline"),
            ("Summits", "7, two of them in an optional pack"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("What is a cairn?",
             "A cairn is a pile of stones that people build as a landmark, often on a mountain top or along a "
             "trail. In Windcairn you try to build a tall one without it falling over."),
            ("When can I play Windcairn?",
             "The game is still in development, without a set release date. Beta testers get to try it first."),
            ("Do all players get the same stones?",
             "In the Daily Cairn, yes: the same summit, the same stones and the same gusts for everyone. In a "
             "normal run the stones are random."),
            ("Does Windcairn need an internet connection?",
             "No. It plays offline. You only need a connection for optional things such as a rewarded video or a "
             "cloud backup."),
        ],
        "cta": "Try to keep it standing",
        "related": ["boltglide", "ponderwick", "cragroost"],
    },
]
