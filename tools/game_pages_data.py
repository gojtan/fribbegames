"""Content for the game landing pages, one dict per title. Built by build_game_pages.py.

Text follows each game's own Play listing (assets/branding/store_listing.md in the game project), so the
site and the store use the same keywords. One main keyword phrase per page sits in the SEO title, the
meta description, the kicker and a few times in the body. Never reuse a sentence between games.

Fields: slug, name, full_name, package, home_card (id of the card on index.html), kind ("game" or "app"),
seo_title (<= ~60 chars), meta_description (<= ~155 chars), kicker, tagline, intro, genres, accent, glow,
orientation ("portrait"/"landscape"), video (or None: the phone shows phone.webp), features, loop_title,
loop, facts, faq, screenshots, cta, related (slugs).
"""

FREE_IAP = "Free, optional in-app purchases"
REWARDED = "Optional rewarded ads only, no forced ads"


def shots(*pairs: tuple[str, str]) -> list[tuple[str, str]]:
    return [(f"{name}.webp", alt) for name, alt in pairs]


GAMES: list[dict] = [
    {
        "slug": "delvenomics",
        "name": "Delvenomics",
        "trailer": "JMZd_6qwENU",
        "full_name": "Delvenomics: Idle Dungeon",
        "package": "com.delvenomics.idledungeons",
        "home_card": "delvenomics",
        "seo_title": "Delvenomics – Idle Dungeon Tycoon for Android | FribbeGames",
        "meta_description": (
            "Build a dungeon empire in Delvenomics, an idle dungeon tycoon for Android. "
            "Send heroes on expeditions, hire managers, beat bosses and earn gold offline."),
        "kicker": "Idle dungeon tycoon · Android",
        "tagline": "Grow one rat-infested cellar into an empire of 19 dungeons that earns gold while you sleep.",
        "intro": (
            "Delvenomics is an idle dungeon game where every tap grows your business. Send heroes on "
            "expeditions, level up your dungeons, hire managers to automate the work and watch the gold "
            "climb. Then prestige for Soul Coins and do it all again, faster and bigger."),
        "genres": ["Idle", "Tycoon", "Management", "Incremental"],
        "accent": "#f2c15b", "glow": "#4b3bb8",
        "features_h": 'Nineteen dungeons, starting with a rat cellar',
        "shots_h": 'From the Rat Cellar to the Primordial Core',
        "features_intro": "Short sessions or long ones, both work. Here is what keeps the gold coming.",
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
        "loop_title": "The idle loop",
        "loop": [
            ("Send", "Send heroes into a dungeon and collect the gold they bring back."),
            ("Upgrade", "Level dungeons up and hit speed milestones for faster runs."),
            ("Automate", "Hire a manager so the dungeon runs while you are away."),
            ("Prestige", "Reset for Soul Coins and start the next run stronger."),
        ],
        "video": {"alt": "Delvenomics gameplay: scrolling through dungeons with managers, levels and growing gold income",
                  "duration": "PT17S"},
        "hero_alt": "Delvenomics key art, a golden treasure chest under a glowing dungeon arch",
        "screenshots": shots(
            ("empire", "Build a dungeon empire: the dungeon list with gold income and upgrades"),
            ("dungeons", "19 dungeons to discover, such as the Dragon Keep, Stormspire and Clockwork Sanctum"),
            ("levels", "Level up to 1,000 with speed milestones in the Rat Cellar and Goblin Tunnels"),
            ("bosses", "Defeat dungeon bosses like the Drowned Oracle for Bronze to Diamond trophies"),
            ("prestige", "Soul Coin prestige that grows with all the gold you have earned"),
            ("guild", "The Guild Hall with daily contracts, research, milestones and dispatch teams"),
            ("events", "Weekend events and Blitz expeditions with their own rewards"),
            ("offline", "Offline earnings: the welcome back report after time away"),
        ),
        "facts": [
            ("Genre", "Idle dungeon tycoon"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED),
            ("Offline earnings", "Yes, managers keep working"), ("Cloud backup", "Yes, via Google Play Games"),
            ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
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
        "cta": "Start your dungeon empire",
        "related": ["oathdelver", "cinderquay", "moon-bakery"],
    },
    {
        "slug": "oathdelver",
        "name": "Oathdelver",
        "trailer": "ni08lxaciKg",
        "full_name": "Oathdelver: Idle Dungeon RPG",
        "package": "com.delvenomics.delvebound",
        "home_card": "delvebound",
        "seo_title": "Oathdelver – Idle Dungeon RPG for Android | FribbeGames",
        "meta_description": (
            "Oathdelver is an idle dungeon RPG for Android. Swear oaths that make the fight harder, build your hero, "
            "beat eight region bosses and return stronger."),
        "kicker": "Idle dungeon RPG · Android",
        "tagline": "Your hero does the fighting. You choose the build that pushes them deeper.",
        "intro": (
            "Oathdelver is an idle dungeon RPG where you can make the rules harder on purpose. Choose a sword, a bow "
            "or magic, collect weapons, armor and rings, and swear oaths that pay off the next time your hero "
            "starts the descent."),
        "genres": ["Idle RPG", "Auto-battle", "Loot", "Dark fantasy"],
        "accent": "#e6b866", "glow": "#2f5f86",
        "features_h": 'Swear an oath, then live with it',
        "shots_h": 'Oaths, bosses and a long way down',
        "features_intro": "An auto-battler where the choices are yours: class, gear, talents and which oaths to swear.",
        "features": [
            ("Six oaths to swear",
             "After the first boss you can bind your hero to a harder rule. No healing, twice as many enemies, "
             "half your health or no skills at all. Start with one oath and work up to three at once. If it goes "
             "badly you can break an oath, and all you lose is its bonus."),
            ("A new descent",
             "Once you have beaten the second region you can go back to the first level for Oath Marks. The oaths "
             "you kept raise the payout, and Marks buy permanent boons. Your level, talents, skills, equipment "
             "and mounts come with you, while gold, materials and Forge ranks start over."),
            ("Choose your class",
             "Fight up close with a sword, strike from a distance with a bow or unleash magic. Grow your class "
             "through talents and skills, then pick a specialization that shapes the whole build."),
            ("Eight regions, eight bosses",
             "Explore ember mines, haunted crypts, glowing mushroom groves, frozen hollows, starlit canopies "
             "and a fallen citadel. Every region has its own monsters and a boss with special abilities."),
            ("Loot and forge your gear",
             "Weapons, armor and rings drop in battle. Compare them, upgrade your favorites and reroll the "
             "bonuses that suit your hero, then make it stronger in the Forge."),
            ("Dungeons and a weekly trial",
             "Dedicated dungeons feed skill and mount progression, and a weekly trial with changing rules "
             "tests your build floor by floor."),
            ("Mounts and a bestiary",
             "Unlock mounts whose automatic abilities fight beside your hero, and fill the bestiary for "
             "permanent bonuses as you defeat new monsters."),
            ("Progress while away",
             "Your hero keeps gathering gold and materials while you are offline. Come back, upgrade and "
             "carry on the journey."),
        ],
        "loop_title": "How a run plays",
        "loop": [
            ("Fight", "Your hero battles waves of enemies on their own."),
            ("Loot", "Pick up gear and compare it with what you wear."),
            ("Build", "Spend talents, train and forge to grow stronger."),
            ("Push", "Beat the region boss, or begin a new descent when you get stuck."),
        ],
        "video": {"alt": "Oathdelver gameplay: a hero auto-battling through crypts, groves and frozen regions",
                  "duration": "PT16S"},
        "hero_alt": "Oathdelver key art, a lone hero looking out over ruined stone bridges in a dark fantasy world",
        "screenshots": shots(
            ("oaths", "The oath list, where a hero swears to fight without healing for more Oath Marks"),
            ("horde", "A warrior facing twice as many enemies after swearing to face them all"),
            ("descent", "Permanent boons bought with Oath Marks from kept oaths"),
            ("classes", "Choosing between Warrior, Ranger and Mage"),
            ("regions", "Battles in Mycelium Grove, Frostglass Hollow and Starfall Canopy"),
            ("build", "The mage talent tree with skills and specializations"),
            ("forge", "The forge, where weapons and armor are upgraded"),
            ("mounts", "Mounts that fight beside the hero, such as the Crystal Stag"),
        ),
        "facts": [
            ("Genre", "Idle RPG, auto-battle"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Classes", "Sword, bow and magic"),
            ("Offline progress", "Yes, gold and materials"), ("Cloud backup", "Yes, via Google Play Games"),
            ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("What are oaths in Oathdelver?",
             "Oaths are optional rules that make campaign battles harder, such as fighting without healing or "
             "against twice as many enemies. Each oath you keep adds to the Oath Marks you earn when you begin a "
             "new descent, and Marks buy permanent boons."),
            ("Is Oathdelver an idle game?",
             "Yes. Combat is automatic, so your hero fights on their own. You decide the upgrades: gear, "
             "talents, training and which boss to take on next. Progress also continues while you are offline."),
            ("Which classes can I play?",
             "You can fight with a sword, a bow or magic. Each class grows through talents and skills and can "
             "pick a specialization."),
            ("Is Oathdelver free?",
             "Yes, Oathdelver is free on Google Play. It has optional in-app purchases and optional rewarded "
             "videos. Ads are never forced on you."),
            ("How many regions and bosses are there?",
             "There are eight regions, from ember mines to a fallen citadel, and each one ends with a boss that "
             "has its own special abilities."),
            ("Can I continue on a new phone?",
             "Yes. Back up your progress to the cloud with Google Play Games, then restore it on the new phone."),
        ],
        "cta": "Begin your oath",
        "related": ["delvenomics", "boltglide", "sugar-swarm"],
    },
    {
        "slug": "cratewhirl",
        "name": "Cratewhirl",
        "trailer": "V65kFRzT9bs",
        "full_name": "Cratewhirl: Conveyor Puzzle",
        "package": "com.delvenomics.conveyorchaos",
        "home_card": "conveyor",
        "seo_title": "Cratewhirl – Conveyor Belt Puzzle Game | FribbeGames",
        "meta_description": (
            "Cratewhirl is a conveyor belt logic puzzle for Android. Draw belts, route every parcel to its "
            "truck and solve 180 clever shifts with as few belts as you can."),
        "kicker": "Conveyor belt logic puzzle · Android",
        "tagline": "A little planning, a lot of parcel chaos. Draw the belts and get every crate home.",
        "intro": (
            "Cratewhirl is a logic puzzle about conveyor belts. Every parcel needs a route to the truck of its "
            "color, and you draw the belts that take it there. Sorters, gates, stamps and one-way belts turn "
            "simple routes into clever puzzles, and the fewer belts you use, the more stars you earn."),
        "genres": ["Logic puzzle", "Routing", "Planning", "Brain teaser"],
        "accent": "#ffbd72", "glow": "#2c6f86",
        "features_h": 'Draw the belts, deliver the crates, use as few as you can',
        "shots_h": '180 shifts across 18 districts',
        "features_intro": "Easy to start, hard to perfect. Every shift is a small routing puzzle.",
        "features": [
            ("Draw the belts, move the crates",
             "Plan a conveyor route for every parcel and press start. Watch the crates roll, sort and turn, "
             "and fix the route when one ends up at the wrong truck."),
            ("180 clever shifts",
             "Sorters split colors, gates open and close, stamps change parcels on the way and one-way belts "
             "keep traffic moving. Each new piece adds a fresh kind of logic puzzle."),
            ("Fewer belts, more stars",
             "Every shift has a three-star target. Solve it first, then come back and find the tidy route that "
             "uses fewer belts."),
            ("18 districts to deliver",
             "Travel from the Garage District to the Signal Gardens, meet the neighbors and read their letters "
             "and thank-you notes along the way."),
            ("A new puzzle every day",
             "Daily routes, repair shifts and rush hour bring something new to solve, even after the campaign."),
            ("Grow your depot",
             "Spend the coins you earn on six landmarks for your depot and make it your own with decorations, "
             "themes and parcel styles."),
        ],
        "loop_title": "How a shift plays",
        "loop": [
            ("Read", "Look at the parcels, the trucks and the pieces you have."),
            ("Draw", "Lay belts, sorters and gates to build a route."),
            ("Run", "Start the delivery and watch every crate roll."),
            ("Refine", "Use fewer belts to reach the three-star target."),
        ],
        "video": {"alt": "Cratewhirl gameplay: drawing conveyor belts so colored crates reach the matching trucks",
                  "duration": "PT13S"},
        "hero_alt": "Cratewhirl key art with colorful parcels on conveyor belts",
        "screenshots": shots(
            ("routes", "Draw the belts and move the crates to the matching trucks"),
            ("puzzles", "180 clever shifts with sorters, gates, stamps and one-way belts"),
            ("stars", "Fewer belts, more stars: beat the three-star target on every shift"),
            ("depot", "Grow your own depot with six landmarks built from earned coins"),
            ("neighbors", "Meet the neighbors with letters, stories and thank-you gifts"),
            ("journey", "18 districts to deliver, from the Garage District to the Signal Gardens"),
            ("modes", "A new puzzle every day: daily routes, repair shifts and rush hour"),
            ("style", "Make it yours with decorations, themes and parcel styles"),
        ),
        "facts": [
            ("Genre", "Conveyor belt logic puzzle"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Puzzles", "180 shifts in 18 districts"),
            ("Daily content", "Daily routes, repair shifts, rush hour"), ("Language", "English"),
            ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("What kind of game is Cratewhirl?",
             "Cratewhirl is a logic puzzle game. You draw conveyor belts so every parcel reaches the truck of "
             "its color, using sorters, gates, stamps and one-way belts to solve each shift."),
            ("How many levels are there?",
             "There are 180 shifts across 18 districts, plus daily routes, repair shifts and rush hour puzzles."),
            ("How do I get three stars?",
             "Every shift has a target for how many belts you use. Deliver every parcel with as few belts as "
             "the target, or fewer, to earn all three stars."),
            ("Is Cratewhirl free?",
             "Yes, Cratewhirl is free on Google Play, with optional in-app purchases and optional rewarded "
             "videos. Ads are never forced between puzzles."),
        ],
        "cta": "Start your first delivery",
        "related": ["rune-razzle", "tintwell", "purrhaven"],
    },
    {
        "slug": "rune-razzle",
        "name": "Rune Razzle",
        "trailer": "4JSqTXYWDOA",
        "full_name": "Rune Razzle: Magic Match 3",
        "package": "com.fribbegames.runecascade",
        "home_card": "runerazzle",
        "seo_title": "Rune Razzle – Magic Match 3 Puzzle Game | FribbeGames",
        "meta_description": (
            "Rune Razzle is a cozy magic match 3 puzzle for Android with 1000 levels. Swap glowing runes, set off "
            "cascades and play at your own pace with no timers."),
        "kicker": "Relaxing match 3 puzzle · Android",
        "tagline": "One swap, a chain of sparkling runes and that just-one-more-level feeling.",
        "intro": (
            "Rune Razzle is a cozy match 3 puzzle adventure with 1,000 handcrafted levels. Swap glowing runes, "
            "set off cascades that keep on falling and travel across floating ruins at your own pace. No "
            "timers, no pressure and no forced ads."),
        "genres": ["Match 3", "Puzzle", "Relaxing", "Casual"],
        "accent": "#d2a6ff", "glow": "#6b3fd4",
        "features_h": 'Swaps, cascades and runes you make yourself',
        "shots_h": 'Four worlds and 1,000 levels',
        "features_intro": "Think as long as you like. Every level is a fresh little puzzle.",
        "features": [
            ("Swap, match, cascade",
             "Line up three runes and watch them shatter. New runes tumble into place, matches chain into "
             "combos and one clever move can clear half the board."),
            ("Make your own magic",
             "Match four for a lightning rune that clears a row or column. Match five, or make an L or T shape, "
             "for a nova that blasts everything around it. Swap two specials together for a bigger show."),
            ("1,000 levels, four worlds",
             "Sky ruins, wildwood shrines, prism caverns and an ember workshop. Collect runes, crack ice, break "
             "chains and stone, wake altars, free key runes and guide golden relics to the bottom."),
            ("Charge your Rune Burst",
             "Every rune you clear charges your Rune Burst. When it is full you choose where it lands and blast "
             "open the trickiest corner of the board."),
            ("Chests and a free daily hammer",
             "Open a journey chest every few levels, claim a free rune hammer every day and bring a starting "
             "boost into a tough puzzle."),
            ("Weekly Trail and leaderboard",
             "A new three-stage Weekly Trail arrives every Monday with its own reward chest. Unlock achievements "
             "and climb the Google Play Games leaderboard."),
        ],
        "loop_title": "How a level plays",
        "loop": [
            ("Swap", "Swap two neighboring runes to make a match."),
            ("Chain", "Let new runes fall and chain into cascades."),
            ("Combine", "Build lightning and nova runes, then swap them together."),
            ("Burst", "Aim your charged Rune Burst where the goal is hardest."),
        ],
        "video": None,
        "phone_alt": "Rune Razzle gameplay: a match 3 board of glowing runes in a sky ruin level",
        "hero_alt": "Rune Razzle board of glowing runes",
        "screenshots": shots(
            ("burst", "A Rune Burst clearing a whole row and column of runes"),
            ("calm", "The Rune Razzle title screen with the Rune Keeper on a floating island"),
            ("specials", "A lightning rune sweeping across the board"),
            ("cascade", "Runes tumbling into a cascade after one swap"),
            ("goals", "A level with golden relics to free from ice, chains and stone"),
            ("levels", "The level map of Whispering Arches, one of 1,000 levels"),
            ("chests", "A boost chest with a rune hammer inside"),
        ),
        "facts": [
            ("Genre", "Match 3 puzzle"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Levels", "1,000 in four worlds"),
            ("Timers", "None, play at your own pace"), ("Cloud backup", "Yes, via Google Play Games"),
            ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Does Rune Razzle have timers?",
             "No. There are no timers, so you can think about every move for as long as you like."),
            ("How many levels does Rune Razzle have?",
             "There are 1,000 handcrafted levels across four worlds: sky ruins, wildwood shrines, prism caverns "
             "and an ember workshop."),
            ("How do I make special runes?",
             "Match four in a row for a lightning rune. Match five, or an L or T shape, for a nova. Swap two "
             "special runes together for an even bigger effect."),
            ("Is Rune Razzle free?",
             "Yes. Rune Razzle is free on Google Play. Watching a video for a bonus is always your choice, and "
             "optional in-app purchases are available."),
            ("Can I move my progress to a new phone?",
             "Yes. Back up to the cloud with Google Play Games and continue on your new phone."),
        ],
        "cta": "Make your first cascade",
        "related": ["cratewhirl", "tintwell", "purrhaven"],
    },
    {
        "slug": "moon-bakery",
        "name": "Moon Bakery",
        "trailer": "n0HwlOBqaOk",
        "full_name": "Moon Bakery: Idle Cookie Game",
        "package": "com.fribbegames.moonbakery",
        "home_card": "moon-bakery",
        "seo_title": "Moon Bakery – Idle Cookie Game for Android | FribbeGames",
        "meta_description": (
            "Moon Bakery is a cozy idle cookie game for Android. Tap the Moon Oven, hire Space Mice, catch "
            "golden comets and bake across the galaxy, even offline."),
        "kicker": "Idle cookie clicker · Android",
        "tagline": "You are a cheerful moon with an oven in its belly, and the galaxy is hungry for star cookies.",
        "intro": (
            "Moon Bakery is a relaxing idle clicker. Tap the Moon Oven to bake, hire Space Mice to knead the "
            "dough and grow your idle bakery from a handful of cookies to a Cookie Singularity that bakes "
            "every cookie, everywhere, all at once."),
        "genres": ["Idle", "Clicker", "Tycoon", "Cozy"],
        "accent": "#ffd36b", "glow": "#7a3fc8",
        "features_h": 'A bakery that grows past the Moon',
        "shots_h": 'Comets, aliens and a very hot oven',
        "features_intro": "Play in short bursts or for hours. Every cookie brings the next building closer.",
        "features": [
            ("Tap, combo, bake",
             "Tap fast to fill the combo bar and bake up to 3x the cookies per tap. Upgrade your Rolling Pin "
             "to make every tap count."),
            ("A galaxy-sized bakery",
             "Unlock 12 cosmic buildings, from Space Mice and Robo Bakers to a Sun Forge, a Star Whale and the "
             "Big Bang Oven. Everything you build appears around your moon."),
            ("Catch golden comets",
             "Keep an eye on the sky. A Golden Comet can start a Frenzy, a Click Storm or drop a big lucky "
             "cookie bonus."),
            ("Help hungry aliens",
             "Zib, Glorp, Lady Lumen and friends drop by with quick orders. Finish them before the timer runs "
             "out for a big reward."),
            ("Recipes and the Star Map",
             "Research 31 treats in the Recipe Lab and complete 20 constellations on the Star Map. Every one is "
             "a bonus that stays forever."),
            ("Go supernova",
             "Blow up your bakery for Stardust that boosts production, or spend it on perks like Auto Baker, "
             "Lucky Stars and Comet Magnet."),
        ],
        "loop_title": "The baking loop",
        "loop": [
            ("Tap", "Tap the Moon Oven and keep the combo going."),
            ("Build", "Buy bakers and buildings that bake on their own."),
            ("Boost", "Catch comets, finish alien orders and research recipes."),
            ("Supernova", "Reset for Stardust and bake faster next time."),
        ],
        "video": {"alt": "Moon Bakery gameplay: tapping the smiling Moon Oven as cookies and buildings grow",
                  "duration": "PT15S"},
        "hero_alt": "Moon Bakery key art, a smiling moon with an oven in its belly",
        "screenshots": shots(
            ("tap", "Tap, combo, bake: fill the combo bar for up to 3x cookies per tap"),
            ("galaxy", "Bake across the galaxy with 12 cosmic buildings around your moon"),
            ("comets", "Catch golden comets for Frenzy and Click Storm boosts"),
            ("aliens", "Help hungry aliens with quick orders for big rewards"),
            ("lab", "Invent new recipes in the Recipe Lab for permanent bonuses"),
            ("supernova", "Go supernova and start over stronger with Stardust"),
            ("style", "Dress up your moon with new looks from weekly events"),
        ),
        "facts": [
            ("Genre", "Idle cookie clicker"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED),
            ("Offline baking", "Up to 8 hours, longer with perks"), ("Account", "None needed, plays offline"),
            ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Does Moon Bakery bake while I am away?",
             "Yes. Your bakers keep working for up to 8 hours while you are offline, and longer with the right "
             "perks and recipes."),
            ("What is Supernova in Moon Bakery?",
             "Supernova resets your bakery and turns it into Stardust. Stardust boosts production, or you "
             "can spend it on perks like Auto Baker, Lucky Stars and Comet Magnet."),
            ("Do I need an internet connection?",
             "No. Moon Bakery plays offline and needs no account."),
            ("Is Moon Bakery free?",
             "Yes, Moon Bakery is free on Google Play with optional in-app purchases. Videos for a bonus are "
             "always optional."),
        ],
        "cta": "Fire up the Moon Oven",
        "related": ["lumen-grove", "orbit-station", "delvenomics"],
    },
    {
        "slug": "lumen-grove",
        "name": "Lumen Grove",
        "trailer": "xxu6_jevrqs",
        "full_name": "Lumen Grove: Cozy Idle Garden",
        "package": "com.fribbegames.lumengrove",
        "home_card": "lumen-grove",
        "seo_title": "Lumen Grove – Cozy Idle Garden Game | FribbeGames",
        "meta_description": (
            "Lumen Grove is a cozy idle garden game for Android. Harvest light from glowing groves, hire "
            "spirits, send them on journeys and grow a shining floating island."),
        "kicker": "Cozy idle garden game · Android",
        "tagline": "A calm, glowing garden floating in the night sky that keeps growing while you rest.",
        "intro": (
            "Lumen Grove is a relaxing idle garden game. Harvest light from glowing moss, firefly hollows and "
            "moonpetal meadows, hire gentle spirits to tend your groves and watch a single little tree grow "
            "into a shining world of aurora, crystals and orbiting stars."),
        "genres": ["Idle", "Garden", "Relaxing", "Cozy"],
        "accent": "#9df0d4", "glow": "#2a7c90",
        "features_h": 'A glowing garden and the spirits who tend it',
        "shots_h": 'From the first moss to the Dawn Path',
        "features_intro": "A garden game you can play in short bursts or leave to grow on its own.",
        "features": [
            ("A garden that grows with you",
             "Everything you grow appears on your floating island: dancing fireflies, glowing blossoms, "
             "crystals, rippling auroras and starseeds that orbit the canopy."),
            ("Harvest and grow",
             "Start a harvest in each grove and grow it level by level. At levels 25, 50 and 100, and at "
             "every milestone after that, a grove harvests twice as fast."),
            ("Hire spirits",
             "Each grove has its own spirit, from Mosslings and Flickers to Petalwyns. Spirits harvest for you, "
             "even while you are offline."),
            ("Send spirits on journeys",
             "Send spirits to the Moonwell, the Prism Caverns or the Silent Nebula, and watch them come home "
             "with lumen, Starshards and rare Dawn Seeds."),
            ("Eclipse and the Dawn Path",
             "Let the grove fade into darkness and bloom again stronger. Every Dawn Seed adds lumen forever, "
             "and the Dawn Path opens new groves, relics and styles."),
            ("Weekend festivals",
             "Every weekend brings a festival such as the Starfall Festival or Aurora Nights, with event "
             "points and a track of rewards."),
        ],
        "loop_title": "The garden loop",
        "loop": [
            ("Harvest", "Start a harvest in a grove and collect the lumen."),
            ("Grow", "Level groves up and reach the speed milestones."),
            ("Hire", "Give each grove a spirit that harvests for you."),
            ("Eclipse", "Let the grove fade and bloom again stronger."),
        ],
        "video": {"alt": "Lumen Grove gameplay: a glowing tree on a floating island under an aurora, and its groves",
                  "duration": "PT16S"},
        "hero_alt": "Lumen Grove key art, a glowing tree on a floating island at night",
        "screenshots": shots(
            ("garden", "Grow a glowing night garden on a floating island"),
            ("spirits", "Hire spirits to harvest your groves, even while you are away"),
            ("journeys", "Send spirits on journeys for Starshards and Dawn Seeds"),
            ("stars", "Light up your constellation with research in the Observatory"),
            ("festivals", "Weekend festivals with event points and rewards"),
            ("eclipse", "Bloom again stronger after an eclipse with Dawn Seeds"),
            ("style", "Dress up your tree with 17 tree and sky styles"),
        ),
        "facts": [
            ("Genre", "Idle garden game"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED),
            ("Offline progress", "Up to 8 hours, longer with research"), ("Account", "None needed, plays offline"),
            ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Does my garden grow while I am offline?",
             "Yes. Spirits keep harvesting while you are away, for up to 8 hours and longer with research and "
             "relics."),
            ("What is an Eclipse in Lumen Grove?",
             "An Eclipse lets the grove fade into darkness so it can bloom again stronger. You earn Dawn Seeds "
             "that each add lumen forever and open the Dawn Path."),
            ("Is Lumen Grove relaxing?",
             "Yes. It is a calm idle garden game with a dreamy soundtrack. Play in short bursts or let it grow "
             "on its own."),
            ("Is Lumen Grove free?",
             "Yes, Lumen Grove is free on Google Play, with optional in-app purchases and optional videos."),
        ],
        "cta": "Light the first moss",
        "related": ["moon-bakery", "tintwell", "orbit-station"],
    },
    {
        "slug": "sugar-swarm",
        "name": "Sugar Swarm",
        "trailer": "EwhxLn4SYTM",
        "full_name": "Sugar Swarm: Tower Defense",
        "package": "com.fribbegames.sugarswarm",
        "home_card": "sugar-swarm",
        "seo_title": "Sugar Swarm – Candy Tower Defense Game | FribbeGames",
        "meta_description": (
            "Sugar Swarm is a colorful candy tower defense game for Android. Build sweet towers, pop the gummy "
            "swarm and beat a boss in each of 10 candy worlds."),
        "kicker": "Candy tower defense · Android",
        "tagline": "The candy swarm is coming for your cake, and only your kitchen machines stand in the way.",
        "intro": (
            "Sugar Swarm is a cozy, colorful tower defense game. Gummy candies roll down a winding frosting "
            "road, and you place towers anywhere off the road, upgrade them and pop the swarm layer by layer "
            "before it reaches the most delicious cake in the land."),
        "genres": ["Tower defense", "Strategy", "Casual", "Offline"],
        "accent": "#ff92c4", "glow": "#b44a82",
        "orientation": "landscape",
        "features_h": 'Towers, candy and a cake to protect',
        "shots_h": 'Ten candy worlds and their bosses',
        "features_intro": "Classic round-based tower defense, made for touch and full of candy.",
        "features": [
            ("Pop, split and splat",
             "Every hit pops a layer off a candy. Big candies split into smaller ones, chocolate shells make "
             "sprinkles bounce off, and fizzy, frosted and sticky candies each need their own plan."),
            ("Eight sweet towers",
             "Every tower has two upgrade paths and a crown at the top tier that unlocks a super ability. Only "
             "one path can reach the top, so choose wisely."),
            ("100 levels, 10 candy worlds",
             "Travel from Sweet Meadows to the far end of the candy map. Earn up to three stars on every level, "
             "then replay it on Hard for a pink star."),
            ("A boss in every world",
             "King Gumball calls in help, Choco Brute hides in fresh chocolate and Fizz Titan dashes for your "
             "cake. Every world ends with a giant boss."),
            ("Grow stronger every run",
             "Win or lose, every run earns gold for the talent tree: fire faster, start with more coins, get "
             "extra lives and unlock new towers."),
            ("Endless mode and daily challenge",
             "See how long your cake survives against bigger and faster waves, compare scores on the global "
             "leaderboard and play a new daily map with a twist."),
        ],
        "loop_title": "How a level plays",
        "loop": [
            ("Place", "Put towers anywhere off the frosting road."),
            ("Pop", "Pop candies layer by layer as the waves roll in."),
            ("Upgrade", "Pick an upgrade path and aim for the crown tier."),
            ("Grow", "Spend gold in the talent tree for the next run."),
        ],
        "video": {"alt": "Sugar Swarm gameplay: candy towers popping gummy candies on a frosting road to protect a cake",
                  "duration": "PT15S"},
        "hero_alt": "Sugar Swarm key art, gummy candies on a frosting road heading for a cake",
        "screenshots": shots(
            ("battle", "Pop the candy swarm with sweet towers along the frosting road"),
            ("towers", "Eight sweet towers with two upgrade paths and super abilities"),
            ("boss", "Beat a boss in every world, like Choco Brute"),
            ("worlds", "100 levels across 10 candy worlds with stars to earn"),
            ("endless", "Endless mode: how far can you go?"),
            ("talents", "Grow stronger every run in the talent tree"),
            ("skins", "Collect tower skins and road styles"),
            ("victory", "Sweet victory with three stars"),
        ),
        "facts": [
            ("Genre", "Candy tower defense"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Levels", "100 in 10 candy worlds"),
            ("Modes", "Campaign, Hard, Endless, Daily"), ("Offline", "Yes, plays offline"),
            ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("How many levels does Sugar Swarm have?",
             "There are 100 campaign levels across 10 candy worlds, each with a boss. Every level can be "
             "replayed on Hard, and Endless mode and a daily challenge add more."),
            ("Can I play Sugar Swarm offline?",
             "Yes. Sugar Swarm plays offline. Ads only appear when you choose to watch one for a bonus."),
            ("Do tower skins make towers stronger?",
             "No. Skins and road styles only change the look, never the power."),
            ("Is Sugar Swarm free?",
             "Yes, Sugar Swarm is free on Google Play, with optional in-app purchases."),
        ],
        "cta": "Defend the cake",
        "related": ["boltglide", "gold-rush", "oathdelver"],
    },
    {
        "slug": "purrhaven",
        "name": "Purrhaven",
        "trailer": "8pACrEVmSSs",
        "full_name": "Purrhaven: Cozy Cat Café Merge",
        "package": "com.fribbegames.purrhaven",
        "home_card": "purrhaven",
        "seo_title": "Purrhaven – Cozy Cat Café Merge Game | FribbeGames",
        "meta_description": (
            "Purrhaven is a cozy cat café merge game for Android. Merge coffee and treats into recipes, serve "
            "guests, decorate your café and welcome lovable cats."),
        "kicker": "Cozy cat café merge · Android",
        "tagline": "A little coffee, a little merging and plenty of cats.",
        "intro": (
            "Purrhaven is a cozy merge game set in a cat café. Merge ingredients into delicious recipes, serve "
            "your guests and use your earnings to decorate the café. Welcome new cats, get to know their "
            "personalities and pick your favorite companion."),
        "genres": ["Merge", "Cozy", "Cats", "Decorating"],
        "accent": "#f3c38c", "glow": "#8f5c2c",
        "features_h": 'Merge treats, serve guests, meet the cats',
        "shots_h": 'A café full of cats',
        "features_intro": "Play at your own pace. No timers rushing you and no forced ads.",
        "features": [
            ("Merge café treats",
             "Merge coffee, pastries, tea and berries into tasty recipes, step by step, until the perfect "
             "order is ready."),
            ("Serve your guests",
             "Quick, regular and signature guests stop by. Serve them to earn what you need to grow the café."),
            ("Decorate your café",
             "Decorate the Fika nook, then unlock cozy new rooms and watch the café change piece by piece."),
            ("Welcome lovable cats",
             "Every cat has a personality and a story. Pet them, open friendship memories and choose a "
             "companion."),
            ("Follow little stories",
             "Little stories unfold as your café grows, one cozy moment at a time."),
            ("Fika at your own pace",
             "Complete daily tasks, upgrade your kitchen and take a well-earned fika break. Videos are always "
             "optional."),
        ],
        "loop_title": "The café loop",
        "loop": [
            ("Merge", "Combine ingredients into recipes on the board."),
            ("Serve", "Fill guest orders for coins and stars."),
            ("Decorate", "Spend your earnings on café upgrades."),
            ("Befriend", "Welcome cats and unlock their stories."),
        ],
        "video": {"alt": "Purrhaven gameplay: merging café treats and decorating a cozy cat café",
                  "duration": "PT15S"},
        "hero_alt": "Purrhaven key art, seven cats behind a café counter with coffee treats to merge",
        "screenshots": shots(
            ("merge", "Merge cozy café treats into recipes"),
            ("cafe", "Decorate your café room by room"),
            ("cats", "Befriend 24 lovable cats, each with a personality"),
            ("guests", "Serve guests their favourites and make them smile"),
            ("rooms", "Unlock cozy new rooms in the café"),
            ("recipes", "Discover 80 recipes and fill the album"),
            ("memories", "Pet your cats and share little memories"),
        ),
        "facts": [
            ("Genre", "Cozy merge game"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", "Optional videos only, no forced ads"),
            ("Timers", "No timers rushing you"), ("Cloud backup", "Yes, via Google Play Games"),
            ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("What kind of game is Purrhaven?",
             "Purrhaven is a cozy merge game. You merge ingredients into recipes, serve guests in a cat café, "
             "decorate rooms and get to know the cats who live there."),
            ("Are there forced ads in Purrhaven?",
             "No. Videos are always optional, and the Fika Pass lets you claim their rewards without watching."),
            ("Can I move my café to a new phone?",
             "Yes. Save a cloud backup with Google Play Games before switching phones and restore it on the "
             "new one."),
            ("Is Purrhaven free?",
             "Yes, Purrhaven is free on Google Play, with optional in-app purchases."),
        ],
        "cta": "Open your café",
        "related": ["tintwell", "lumen-grove", "rune-razzle"],
    },
    {
        "slug": "gold-rush",
        "name": "Gold Rush: Hook & Haul",
        "trailer": "5lHZ6spbegE",
        "full_name": "Gold Rush: Hook & Haul",
        "package": "com.fribbegames.goldrushhook",
        "home_card": "gold-rush",
        "seo_title": "Gold Rush: Hook & Haul – Arcade Gold Mining | FribbeGames",
        "meta_description": (
            "Gold Rush: Hook & Haul is an arcade gold mining game for Android. Time your swinging hook, haul "
            "gold, gems and treasure, and upgrade your gear mine by mine."),
        "kicker": "Arcade gold mining · Android",
        "tagline": "Every cast is a choice: a quick gem now, or a heavy nugget before the clock runs out?",
        "intro": (
            "Gold Rush: Hook & Haul is an arcade gold mining game. Your hook swings back and forth on its own, "
            "and you choose the moment to launch it. Haul gold nuggets, diamonds, rubies and treasure chests "
            "to the surface, and use dynamite on a catch you do not want."),
        "genres": ["Arcade", "Mining", "Casual", "Offline"],
        "accent": "#ffcd52", "glow": "#8f5a12",
        "features_h": 'One hook, a lot of gold and a few moving targets',
        "shots_h": 'Down the gold trail',
        "features_intro": "Quick to learn and made for short sessions, one cast at a time.",
        "features": [
            ("Aim, hook and haul",
             "Collect gold nuggets, diamonds, rubies and treasure chests. Heavy rocks slow your winch, so blast "
             "the catches you do not want with dynamite."),
            ("Outsmart moving targets",
             "From level 20, diamond moles carry gems across the mine. Rolling rocks and timed gates follow, more "
             "of them the deeper you dig."),
            ("Upgrade your mining gear",
             "Spend gold on Hook Strength, Reel Speed, Gem Value, Time Bonus and Dynamite Capacity, and build "
             "the miner that fits your style."),
            ("Follow the gold trail",
             "Walk your miner along the trail map from mine to mine. Every fifth level unlocks a 20-second bonus "
             "mine packed with gold."),
            ("Relics and contracts",
             "Complete contracts, collect rare relics for your album and claim a daily reward."),
            ("Daily Mine",
             "New in version 1.0.1: one new mine every day, the same for everyone. All players dig with the same "
             "gear for 60 seconds, so only your aim counts."),
            ("Online leaderboards",
             "New in version 1.0.1: compare your best Daily Mine run and your highest level with other players."),
            ("Three stars per level",
             "New in version 1.0.1: beat the target, do it fast and leave the rocks behind. Replay cleared levels "
             "to collect the stars you missed."),
            ("Play offline",
             "No connection needed to play. Every level is a short burst that fits into a coffee break."),
        ],
        "loop_title": "How a mine plays",
        "loop": [
            ("Watch", "The hook swings on its own. Wait for the right angle."),
            ("Cast", "Tap to launch and grab gold, gems or treasure."),
            ("Haul", "Reel it in before the timer reaches zero."),
            ("Upgrade", "Spend your gold on stronger, faster gear."),
        ],
        "video": {"alt": "Gold Rush: Hook & Haul gameplay: a swinging hook grabbing gold nuggets and gems in a mine",
                  "duration": "PT14S"},
        "hero_alt": "Gold Rush: Hook & Haul key art, a miner with gold and gems",
        "screenshots": shots(
            ("haul", "Time your cast and haul the gold to the surface"),
            ("moving", "Outsmart moving targets like diamond moles and rolling rocks"),
            ("bonus", "Hit the bonus mine every fifth level"),
            ("trail", "Follow the gold trail from mine to mine"),
            ("upgrades", "Build your mining gear with five upgrades"),
            ("album", "Collect rare relics for your album"),
        ),
        "facts": [
            ("Genre", "Arcade gold mining"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Sessions", "Short levels, one cast at a time"),
            ("Offline", "Yes, plays offline"), ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("How do you play Gold Rush: Hook & Haul?",
             "The hook swings back and forth on its own. Tap to launch it, grab gold, gems or treasure and reel "
             "it in before time runs out. Reach the target to clear the mine."),
            ("Can I play it offline?",
             "Yes. Gold Rush: Hook & Haul is made for short sessions and plays offline. Only the leaderboards need "
             "a connection, and your scores are sent the next time you are online."),
            ("What is the Daily Mine?",
             "A new mine every day that is the same for everyone, added in version 1.0.1. Everyone uses the same gear "
             "for 60 seconds. Play as often as you like, your best run counts on the leaderboard."),
            ("What can I upgrade?",
             "Hook Strength, Reel Speed, Gem Value, Time Bonus and Dynamite Capacity."),
            ("Is it free?",
             "Yes, it is free on Google Play, with optional in-app purchases and optional rewarded videos."),
        ],
        "cta": "Grab your hook",
        "related": ["boltglide", "sugar-swarm", "cinderquay"],
    },
    {
        "slug": "tintwell",
        "name": "Tintwell",
        "trailer": "8TSa0vR18-4",
        "full_name": "Tintwell: Color by Number",
        "package": "com.fribbegames.tintwell",
        "home_card": "tintwell",
        "seo_title": "Tintwell – Relaxing Color by Number Game | FribbeGames",
        "meta_description": (
            "Tintwell is a calm color by number game for Android. Color animals and classic paintings like "
            "The Starry Night, or turn your own photos into coloring pages."),
        "kicker": "Color by number · Android",
        "tagline": "Take a coloring break, from cute animals to classic paintings and your own photos.",
        "intro": (
            "Tintwell is a calm color by number game. Pick a picture, choose a color from the palette and tap "
            "the areas with the matching number. Watch the picture take shape one piece at a time, from the "
            "broad strokes to the smallest details."),
        "genres": ["Color by number", "Relaxing", "Art", "Coloring"],
        "accent": "#ffae7c", "glow": "#b45a2c",
        "features_h": 'Famous paintings and your own photos, one tap at a time',
        "shots_h": 'Pictures waiting for color',
        "features_intro": "Fill a few areas in a short break, or settle in and finish the whole picture.",
        "features": [
            ("Color famous paintings",
             "Color classic masterpieces such as The Starry Night and Sunflowers, one number at a time."),
            ("Turn photos into coloring pages",
             "Pick a photo, choose how detailed it should be and Tintwell makes a new coloring page right on "
             "your phone. Your photos are never uploaded, and your first photos are free."),
            ("90+ pictures to color",
             "Animals, cozy places, patterns and masterpieces, from an autumn fox to a coral reef."),
            ("Zoom in on every detail",
             "Zoom and pan to reach the tiniest areas, and use a hint when a number is hard to spot."),
            ("Pick up where you left off",
             "Progress is saved automatically, so every picture waits for you right where you stopped."),
            ("Color at your own pace",
             "No timers and no pressure. Color by number for a minute or for an evening."),
        ],
        "loop_title": "How a picture comes together",
        "loop": [
            ("Pick", "Choose a picture from the gallery or a photo."),
            ("Choose", "Select a color from the numbered palette."),
            ("Tap", "Fill every area with the matching number."),
            ("Admire", "Watch the finished picture come to life."),
        ],
        "video": {"alt": "Tintwell gameplay: coloring a numbered picture by number, area by area",
                  "duration": "PT15S"},
        "hero_alt": "Tintwell key art, a coloring page of a fox in a scarf",
        "screenshots": shots(
            ("paintings", "Color famous paintings like The Starry Night"),
            ("photos", "Turn your own photos into coloring pages"),
            ("detail", "Zoom in on every detail with numbered areas"),
            ("gallery", "90+ pictures to color in the gallery"),
            ("complete", "Finish your masterpiece and see it come together"),
            ("pace", "Color at your own pace and pick up where you left off"),
        ),
        "facts": [
            ("Genre", "Color by number"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Pictures", "90+ plus your own photos"),
            ("Photos", "Made on the phone, never uploaded"), ("Cloud backup", "Yes, via Google Play Games"),
            ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Can I color my own photos in Tintwell?",
             "Yes. Pick a photo, choose the level of detail and Tintwell turns it into a color by number page "
             "on your phone. Your photos are never uploaded, and your first photos are free."),
            ("Which paintings can I color?",
             "The gallery has classic paintings such as The Starry Night and Sunflowers, next to animals, cozy "
             "places and patterns."),
            ("Is my progress saved?",
             "Yes. Progress is saved automatically, so you can pick up any picture where you left off."),
            ("Is Tintwell free?",
             "Yes, Tintwell is free on Google Play, with optional in-app purchases."),
        ],
        "cta": "Pick your first picture",
        "related": ["purrhaven", "lumen-grove", "rune-razzle"],
    },
    {
        "slug": "orbit-station",
        "name": "Orbit Station",
        "trailer": "P3QTkD5l4yo",
        "full_name": "Orbit Station: Space Builder",
        "package": "com.fribbegames.orbitstation",
        "home_card": "orbit-station",
        "seo_title": "Orbit Station – Idle Space Station Builder | FribbeGames",
        "meta_description": (
            "Orbit Station is an idle space station tycoon for Android. Build modules, research 25 technologies, "
            "trade with passing ships and warp to new star systems."),
        "kicker": "Idle space station tycoon · Android",
        "tagline": "Turn a lonely hub in orbit into a busy space port full of freighters, labs and reactors.",
        "intro": (
            "Orbit Station is a relaxing idle space station builder. Fill the ring around your hub with "
            "modules, keep energy, food and ore in balance and trade with the ships that dock. Your station "
            "keeps working while you are away, so there is always something new when you come back."),
        "genres": ["Idle", "Space", "Builder", "Tycoon"],
        "accent": "#ffd166", "glow": "#3f3fbf",
        "features_h": 'Build, research and trade in orbit',
        "shots_h": 'Comets, ships and new star systems',
        "features_intro": "Start with one solar panel and one mine. End with a glowing station in orbit.",
        "features": [
            ("Build your space station",
             "Fill the ring with 10 kinds of modules, from Solar Panels and Asteroid Mines to Fusion Reactors "
             "and Habitat Rings. Upgrade them and expand the ring to 12 slots."),
            ("Research new technology",
             "Unlock 25 technologies, from Diamond Drills and LED Farming to Quantum Computers, Space Tourism "
             "and the Warp Drive."),
            ("Trade with passing ships",
             "Freighters dock and pay well for ore and food. Sell on the market, set up Auto-Sell and grow your "
             "credits like a true space tycoon."),
            ("Catch comets",
             "Tap passing asteroids to mine them by hand, and catch comets for a big boost of research and "
             "credits. Or lean back and let the station work."),
            ("Warp to new star systems",
             "Warp to the next system to start over with your Star Charts, which make your station produce "
             "more forever and unlock permanent perks."),
            ("Progress while you are away",
             "The station keeps producing for up to 4 hours offline, 6 with Autopilot research and up to 12 "
             "with the optional Night Shift upgrade."),
        ],
        "loop_title": "The station loop",
        "loop": [
            ("Build", "Place modules in the ring around your hub."),
            ("Balance", "Keep energy, food and ore flowing."),
            ("Trade", "Sell to docking freighters for credits."),
            ("Warp", "Jump to a new star system with Star Charts."),
        ],
        "video": {"alt": "Orbit Station gameplay: a ring of station modules orbiting a glowing hub above Earth",
                  "duration": "PT15S"},
        "hero_alt": "Orbit Station key art, a space station in orbit",
        "screenshots": shots(
            ("station", "Build your space station with modules around the hub"),
            ("comet", "Catch comets as they fly by for research and credits"),
            ("trade", "Trade with passing ships at the docking port"),
            ("upgrade", "Power up every module"),
            ("research", "Unlock 25 technologies in research"),
            ("warp", "The star map, with 12 systems that each have their own rules"),
        ),
        "facts": [
            ("Genre", "Idle space station builder"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Content", "10 modules, 25 technologies, 21 goals"),
            ("Offline progress", "Up to 4 hours, more with upgrades"), ("Language", "English"),
            ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Does Orbit Station keep running offline?",
             "Yes. The station produces for up to 4 hours while you are away, 6 hours with the Autopilot "
             "research and up to 12 hours with the optional Night Shift upgrade."),
            ("What does warping do?",
             "Warping starts your station over in a new star system, but you keep your Star Charts. Every chart "
             "boosts production forever and unlocks permanent perks."),
            ("Do I have to tap all the time?",
             "No. You can tap asteroids and catch comets for bonuses, or play fully idle and let the station do "
             "the work."),
            ("Is Orbit Station free?",
             "Yes, Orbit Station is free on Google Play. A video only plays when you choose one for a bonus."),
        ],
        "cta": "Launch your station",
        "related": ["moon-bakery", "cinderquay", "lumen-grove"],
    },
    {
        "slug": "cinderquay",
        "name": "Cinderquay",
        "trailer": "its6gAdjJ9Q",
        "full_name": "Cinderquay: Idle Ore Harbor",
        "package": "com.fribbegames.cinderquay",
        "home_card": "cinderquay",
        "seo_title": "Cinderquay – Idle Mining Harbor Tycoon | FribbeGames",
        "meta_description": (
            "Cinderquay is an idle mining tycoon for Android. Send cargo boats to volcano islands, haul ore, "
            "smelt bars, craft goods and grow a harbor empire."),
        "kicker": "Idle mining harbor tycoon · Android",
        "tagline": "A sleepy harbor town at the edge of a sea of volcanoes, and an ore empire to build.",
        "intro": (
            "Cinderquay is an idle mining game set on volcano islands. Your cargo boats haul obsidian, sulfur, "
            "copper and rarer treasures home while you tap, plan and craft. Sell the ore at the market, or "
            "smelt it into bars and craft goods worth many times more."),
        "genres": ["Idle", "Mining", "Tycoon", "Harbor"],
        "accent": "#ff9b55", "glow": "#a6421c",
        "features_h": 'A harbor among 16 volcano islands',
        "shots_h": 'Smelters, markets and a harbor crew',
        "features_intro": "A calm idle tycoon for a few minutes or a long evening.",
        "features": [
            ("Chart 16 volcano islands",
             "Research sea charts in the Chart Room to reach new islands, each with its own ores."),
            ("Fix every bottleneck",
             "Every route has a bottleneck. Upgrade quarries, cargo holds and sails to mine faster, carry more "
             "or sail quicker."),
            ("Smelt and craft",
             "Smelt ore into bars, then craft lanterns, engines, crowns and more in your workshop."),
            ("Ride the market tides",
             "Every 8 hours some goods sell for up to x5. Sell raw ore now, or keep it for crafted goods that "
             "pay better."),
            ("Recruit a harbor crew",
             "Recruit managers to run your routes. Every recruit is a surprise, and promoting them earns more "
             "stars."),
            ("Set sail, come back stronger",
             "Head for new waters and earn Fire Pearls that build up your harbor for good: forge, shipyard, "
             "lighthouse and more."),
        ],
        "loop_title": "The harbor loop",
        "loop": [
            ("Haul", "Send cargo boats to volcano islands for ore."),
            ("Upgrade", "Fix the bottleneck on every route."),
            ("Craft", "Smelt bars and craft goods in the workshop."),
            ("Set sail", "Start fresh in new waters with Fire Pearls."),
        ],
        "video": None,
        "phone_alt": "Cinderquay gameplay: cargo boats sailing between smoking volcanic islands and the harbor",
        "hero_alt": "Cinderquay key art, a smoking volcano island with cargo boats",
        "screenshots": shots(
            ("volcano-islands", "Mine a sea of volcano islands with cargo boats"),
            ("bottleneck", "Fix every bottleneck: mine faster, carry more, sail quicker"),
            ("workshop", "Smelt ore into bars and craft goods in the workshop"),
            ("market-tides", "Ride the market tides for up to x5 prices"),
            ("managers", "Recruit a harbor crew of managers"),
            ("chart-room", "Chart 16 islands with research in the Chart Room"),
            ("set-sail", "Set sail and come back stronger with Fire Pearls"),
            ("events", "Expeditions and weekend leagues"),
        ),
        "facts": [
            ("Genre", "Idle mining tycoon"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Islands", "16 volcano islands"),
            ("Offline progress", "Yes, boats keep hauling"), ("Cloud backup", "Yes, via Google Play Games"),
            ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("What do you do in Cinderquay?",
             "You send cargo boats to volcano islands for ore, upgrade quarries, holds and sails, then sell the "
             "ore or smelt and craft it into goods worth much more."),
            ("Does Cinderquay keep earning while I am away?",
             "Yes. Your boats keep hauling ore while the game is closed."),
            ("What are market tides?",
             "Every 8 hours the market shifts and some goods sell for up to x5, so it can pay to keep goods "
             "until the tide turns."),
            ("Is Cinderquay free?",
             "Yes, Cinderquay is free on Google Play, with optional in-app purchases. Rewarded videos are "
             "always optional."),
        ],
        "cta": "Set up your harbor",
        "related": ["delvenomics", "orbit-station", "gold-rush"],
    },
    {
        "slug": "boltglide",
        "name": "Boltglide",
        "trailer": "gMBXCB5UUyM",
        "full_name": "Boltglide: Jetpack Robot Run",
        "package": "com.fribbegames.boltglide",
        "home_card": "boltglide",
        "seo_title": "Boltglide – Jetpack Robot Runner Game | FribbeGames",
        "meta_description": (
            "Boltglide is a fast one-finger jetpack robot runner for Android. Jump, duck and fly through five "
            "neon factory zones and take down their guardians."),
        "kicker": "Jetpack robot runner · Android",
        "tagline": "One little robot, one leaky jetpack and one very long neon factory.",
        "intro": (
            "Boltglide is a fast one-finger jetpack runner. Swipe to jump and duck, hold to fire the jetpack "
            "and run for the gate of light that clears the level. Every level is a little longer and faster "
            "than the last, and built the same way every time, so you can learn it and beat it."),
        "genres": ["Runner", "Arcade", "Action", "Offline"],
        "accent": "#5fe2ff", "glow": "#b03ad8",
        "orientation": "landscape",
        "features_h": 'One finger, a jetpack and five neon zones',
        "shots_h": 'Ships, guardians and paint jobs',
        "features_intro": "A runner you can master, not an endless one.",
        "features": [
            ("One-finger controls",
             "Swipe up to jump crates, pits and saw blades, swipe down to duck under lasers and hold to soar "
             "over walls. Just watch the jetpack tank."),
            ("Turn into a ship",
             "Halfway through a level a portal turns your robot into a ship. Hold to rise, let go to sink and "
             "thread it through laser fences and mine chains."),
            ("Take down the guardians",
             "A guardian blocks the end of every zone. Dodge its shots, grab the EMP cells and zap it three "
             "times to bring it down."),
            ("Five neon zones",
             "Run through the Neon Factory, Acid Works, Furnace Core, Cryo Vault and Orbit Dock, each faster "
             "than the last."),
            ("Coins, power-ups and upgrades",
             "Grab coins, magnets, shields and batteries, then upgrade your jetpack tank, charger, magnet and "
             "luck."),
            ("Paint jobs and missions",
             "Six paint jobs for your robot, three daily challenges and a long list of missions."),
        ],
        "loop_title": "How a level plays",
        "loop": [
            ("Run", "Your robot runs on its own toward the gate of light."),
            ("Dodge", "Swipe to jump and duck, hold to fire the jetpack."),
            ("Fly", "Steer the ship through fences and sliding gaps."),
            ("Beat", "Clear the level and unlock the next, faster one."),
        ],
        "video": {"alt": "Boltglide gameplay: a jetpack robot flying past laser fences in a neon factory",
                  "duration": "PT15S"},
        "hero_alt": "Boltglide key art, a robot with a jetpack in a neon factory",
        "screenshots": shots(
            ("fly", "Fly a jetpack robot: hold to soar over the walls"),
            ("ship", "Turn into a ship and thread the laser fences"),
            ("guardian", "Take down the guardians by grabbing EMP cells"),
            ("zones", "Escape five neon zones, every level faster than the last"),
            ("platforms", "Leap the hovering platforms over bottomless pits"),
            ("levels", "Learn it, then beat it: every level is built the same each time"),
        ),
        "facts": [
            ("Genre", "Jetpack robot runner"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", "Optional, for a second chance or extra coins"),
            ("Controls", "One finger: swipe and hold"), ("Zones", "Five, each with a guardian"),
            ("Offline", "Yes, plays offline"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Is Boltglide an endless runner?",
             "No. Boltglide is level based. Every level is built the same way each time and ends at a gate of "
             "light, so you can learn it and beat it."),
            ("How do the controls work?",
             "One finger: swipe up to jump, swipe down to duck and hold to fire the jetpack. In ship mode you "
             "hold to rise and let go to sink."),
            ("Can I play Boltglide offline?",
             "Yes. Levels are short and the game plays offline."),
            ("Is Boltglide free?",
             "Yes, Boltglide is free on Google Play. You only watch an ad when you want a second chance or "
             "extra coins."),
        ],
        "cta": "Fire up the jetpack",
        "related": ["gold-rush", "sugar-swarm", "oathdelver"],
    },
    {
        "slug": "ponderwick",
        "name": "Ponderwick",
        "trailer": "9H8WTyosId4",
        "full_name": "Ponderwick: Cozy Logic Puzzles",
        "package": "com.fribbegames.ponderwick",
        "home_card": "ponderwick",
        "seo_title": "Ponderwick – Cozy Daily Logic Puzzles | FribbeGames",
        "meta_description": (
            "Ponderwick is a daily puzzle game for Android: seven fresh brain teasers every day, six logic "
            "puzzles and a word game, in a cozy candlelit study."),
        "kicker": "Daily logic & word puzzles · Android",
        "tagline": "Seven fresh brain teasers every day, in a cozy candlelit study.",
        "intro": (
            "Ponderwick is a daily puzzle collection. Every day brings a new set of seven short puzzles, from a "
            "gentle warm-up to a proper head-scratcher: six logic puzzles and one word game. Everyone gets the "
            "same set, so you can compare results with friends, keep your streak going and fill your curio "
            "cabinet one day at a time."),
        "genres": ["Daily puzzles", "Logic", "Word game", "Brain teasers"],
        "accent": "#f0c27a", "glow": "#5b4189",
        "features_h": 'Seven fresh puzzles every day',
        "shots_h": 'Inkblot, Kindred, Bridgework and friends',
        "features_intro": "A few calm minutes a day. Videos only play when you choose them.",
        "features": [
            ("Seven puzzles a day",
             "Lamplight, Waterworks, Owlery, Inkblot, Bridgework, Thread and Kindred, easiest first. The "
             "weekend sets are a little harder."),
            ("Logic without guessing",
             "Every logic puzzle is generated with exactly one solution and can be solved by reasoning alone."),
            ("Kindred, the word game",
             "Guess the hidden word. Every guess is ranked by how close it is in meaning, so each try "
             "points you nearer."),
            ("Fill the curio cabinet",
             "Each finished set adds a curio to that week's shelf. A perfect week brings a rare piece, and long "
             "streaks earn treasures for the top shelf."),
            ("Streaks and the archive",
             "Keep a daily streak, save it once a week when life gets in the way, and catch up on past days "
             "in the archive."),
            ("Free play and stats",
             "Play any puzzle type in Easy, Medium or Hard, beat your best times and follow your stats for "
             "every puzzle."),
        ],
        "loop_title": "The daily routine",
        "loop": [
            ("Open", "A new set of seven puzzles is waiting every day."),
            ("Solve", "Work from the warm-up to the head-scratcher."),
            ("Collect", "Finish the set and a curio lands on the shelf."),
            ("Share", "Compare your result with friends who got the same set."),
        ],
        "video": {"alt": "Ponderwick gameplay: solving the Inkblot, Kindred and Bridgework daily puzzles",
                  "duration": "PT15S"},
        "hero_alt": "Ponderwick key art, an owl reading a star book by candlelight next to an hourglass",
        "screenshots": shots(
            ("daily-set", "Seven fresh puzzles every day"),
            ("kindred", "Find the hidden word by its meaning"),
            ("inkblot", "Ink a hidden picture from the number clues"),
            ("bridgework", "Link every island with bridges"),
            ("thread", "Draw one closed loop around the clues"),
            ("waterworks", "Turn the pipes and let the water flow"),
            ("curio", "Finish the set and win a new curio"),
            ("cabinet", "Fill your curio cabinet week by week"),
        ),
        "facts": [
            ("Genre", "Daily puzzle collection"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED),
            ("Puzzles", "7 a day: 6 logic puzzles and 1 word game"), ("Free play", "Easy, Medium and Hard"),
            ("Cloud backup", "Yes, via Google Play Games"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("What kind of game is Ponderwick?",
             "Ponderwick is a daily puzzle game. Every day you get seven short puzzles: six logic puzzles, such "
             "as a picture logic puzzle (nonogram), a bridges puzzle and a loop puzzle, plus Kindred, a word "
             "game where you find a hidden word by its meaning."),
            ("Does everyone get the same puzzles?",
             "Yes. The daily set is the same for every player, so you can share your result and compare it "
             "with friends."),
            ("Do I ever have to guess?",
             "No. Every logic puzzle has exactly one solution and can be solved by reasoning alone. If you get "
             "stuck, a hint fixes or places one piece for you."),
            ("What happens if I miss a day?",
             "After a streak of two days or more you can save it once a week with a streak saver. Missed days "
             "stay in the archive, where the last seven days are free to catch up on."),
            ("Is Ponderwick free?",
             "Yes, Ponderwick is free on Google Play. Optional purchases remove ad videos, open the whole "
             "archive, add hint packs or unlock extra lighting themes."),
            ("Can I move my progress to a new phone?",
             "Yes. Save a cloud backup with Google Play Games before switching phones and restore it on the "
             "new one."),
        ],
        "cta": "Open today's puzzles",
        "related": ["cratewhirl", "tintwell", "rune-razzle"],
    },
    {
        "slug": "cragroost",
        "name": "Cragroost",
        "trailer": "ZitfgslFgFs",
        "full_name": "Cragroost: Idle Cliff Village",
        "package": "com.fribbegames.cragroost",
        "home_card": "cragroost",
        "seo_title": "Cragroost – Idle Cliff Village Builder | FribbeGames",
        "meta_description": (
            "Cragroost is a calm idle tycoon for Android. Build a cozy village up a mountain cliff, plan your "
            "neighbours, run the lift and climb to the summit."),
        "kicker": "Idle village builder · Android",
        "tagline": "A cozy mountain village that grows straight up a cliff, one ledge at a time.",
        "intro": (
            "Cragroost is a village builder with no flat land to spare, so your town climbs. Start on the valley "
            "floor with a cottage and a goat pen, carve new ledges into the rock and fill them with cheeseries, "
            "bakeries, inns and teahouses. The village keeps earning while you are away."),
        "genres": ["Idle", "Tycoon", "Village builder", "Cozy"],
        "accent": "#f2c46d", "glow": "#4a6f8f",
        "features_h": "No flat land, so the village climbs",
        "shots_h": "From the valley floor to the snowy summit",
        "features_intro": "A calm tycoon for two minutes or an hour, where where you build matters.",
        "features": [
            ("Plan every ledge",
             "Every building cares about its neighbours. A bakery sells more next to cottages, a cheesery wants "
             "goats beside it, and nobody wants to live next to a noisy smithy. Fill a ledge with a full "
             "district and every building there earns more."),
            ("Keep the lift moving",
             "Workers who live on their own ledge walk to work. Everyone else rides the lift. Upgrade it, extend "
             "it higher, or let villagers huff up the stairs."),
            ("A cable car above the clouds",
             "Higher up, a cable car with gondolas carries workers to the top ledges. A smart tycoon builds homes "
             "high up too."),
            ("Four zones, 24 buildings",
             "Climb from the Valley Floor to Cliffside, the Cloudline and the Summit. Each zone unlocks new "
             "buildings, and the higher the inn, the more travellers pay for the view."),
            ("24 landmarks to find",
             "Dig deep enough and the cliff gives up its secrets: an old bell tower, a giant's nest, a frozen "
             "waterfall, dragon bones and hanging gardens. Every landmark is kept forever."),
            ("Move to a new cliff",
             "When the village is ready, move to a richer cliff with a new shape. Earn Guild Seals for permanent "
             "upgrades and build again, faster and taller."),
        ],
        "loop_title": "The village loop",
        "loop": [
            ("Carve", "Cut a new ledge into the cliff."),
            ("Build", "Place buildings next to the right neighbours."),
            ("Lift", "Keep workers moving to every ledge."),
            ("Move", "Start again on a richer cliff with Guild Seals."),
        ],
        "video": {"alt": "Cragroost gameplay: a village of timbered houses climbing a cliff, a cable car above the clouds and lanterns at night",
                  "duration": "PT14S"},
        "hero_alt": "Cragroost key art, a village of timbered houses built on ledges up a mountain cliff",
        "screenshots": shots(
            ("cliff-village", "A village of timbered houses built on ledges up a cliff"),
            ("neighbours", "A cheesery earning more next to the right neighbours"),
            ("lift", "The lift panel, carrying workers to every ledge"),
            ("cable-car", "A cable car serving the high ledges above the clouds"),
            ("summit", "Snowy ledges at the summit of the cliff"),
            ("night", "Lantern-lit inns and teahouses on the cliff at night"),
            ("wishes", "Village wishes with coin and Guild Seal rewards"),
            ("new-cliff", "Moving the village to a richer new cliff"),
        ),
        "facts": [
            ("Genre", "Idle village builder"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED),
            ("Offline progress", "Up to 2 hours, longer with upgrades and landmarks"),
            ("Cloud backup", "Optional, via Google Play Games"),
            ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Does my village earn while I am away?",
             "Yes. The village keeps earning coins while the game is closed, for up to 2 hours at first. Night "
             "Lanterns and landmarks let it earn for longer."),
            ("Why does it matter where I build?",
             "Buildings earn more next to the neighbours they like, and less next to the ones they don't. Workers "
             "also need the lift or the cable car to reach their ledge, so a good layout earns much more."),
            ("What does moving to a new cliff do?",
             "From ledge 8 you can move to a richer cliff with a new shape. You earn Guild Seals for permanent "
             "upgrades, and every landmark you have found stays with you."),
            ("Can I play Cragroost offline?",
             "Yes. Cragroost plays offline and needs no account. Cloud backup through Google Play Games is "
             "optional, for when you switch phones."),
            ("Is Cragroost free?",
             "Yes, Cragroost is free on Google Play. Optional in-app purchases save time, and optional rewarded "
             "videos give boosts such as Market Day. There are no forced ads."),
        ],
        "cta": "Carve your first ledge",
        "related": ["cinderquay", "lumen-grove", "delvenomics"],
    },
    {
        "slug": "claywake",
        "name": "Claywake",
        "trailer": "sePDbBDwBDA",
        "full_name": "Claywake: Idle Golem Builder",
        "package": "com.fribbegames.claywake",
        "home_card": "claywake",
        "seo_title": "Claywake – Idle Golem Builder for Android | FribbeGames",
        "meta_description": (
            "Claywake is an idle golem builder for Android. Fire clay parts in your kiln, press them onto your "
            "golem and watch it fight on its own."),
        "kicker": "Idle golem builder · Android",
        "tagline": "Fire the kiln, wear what comes out, and wake a clay giant.",
        "intro": (
            "In Claywake your hero is made, not hired. Every firing bakes a piece of clay: a horned head, a round "
            "belly, a hammer fist or a glowing rune. Press it onto your golem and it changes in front of you, or "
            "crush it and let the clay feed the next firing."),
        "genres": ["Idle", "Golem builder", "Auto battle", "Incremental"],
        "accent": "#f08a4b", "glow": "#8f4526",
        "features_h": "What you see fighting is what you built",
        "shots_h": "From cracked mud to starclay",
        "features_intro": "The golem does the fighting. You decide what it is made of.",
        "features": [
            ("Seven parts, six kinds of clay",
             "Head, core, arms, legs, glaze and rune, baked in anything from cracked mud to glassy obsidian and "
             "star-flecked starclay. Every part shows on the golem."),
            ("Battles that run themselves",
             "Your golem trades blows with bog toads, quarry moles and shale crabs while you tend the kiln. A "
             "crowned boss blocks the road every tenth stage. When the ring is full, tap for a Slam."),
            ("Match the clay",
             "Five special clays carry a seal. Wear two, four or six parts of the same one and its power wakes, "
             "so sometimes the weaker part is the right part."),
            ("A hotter kiln",
             "Raise the kiln through twenty levels and finer clay comes out more often. The full odds are there "
             "to read in the game."),
            ("149 kinds of parts to find",
             "The gallery remembers every kind you have fired, even the ones you crushed. Each new find earns "
             "you a little more clay from fights."),
            ("The Great Firing",
             "When the road gets too steep, give your golem back to the kiln. The next one is born with heart "
             "clay inside and stays stronger for good."),
        ],
        "video": {"alt": "Claywake gameplay: a mud golem gets a porcelain core, an obsidian arm and a starclay head, then goes back into the kiln",
                  "duration": "PT14S"},
        "hero_alt": "Claywake key art, a terracotta golem with burning shoulders punching a crowned beetle",
        "screenshots": shots(
            ("evolution", "The same golem as a lump of mud, in mixed clay and as a starclay giant"),
            ("new-part", "A new obsidian head compared with the equipped stoneware one"),
            ("boss", "A porcelain golem landing a Slam on a crowned beetle boss"),
            ("clay-set", "A golem dressed in leaves from matching Bramble clay parts"),
            ("gallery", "The gallery of porcelain parts, with silhouettes for the ones left to find"),
            ("kiln", "Upgrading the kiln to level 9 for finer clay"),
            ("idle", "An obsidian golem fighting in the Thornwood Clearing"),
        ),
        "facts": [
            ("Genre", "Idle golem builder"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED),
            ("Offline progress", "Up to 8 hours, longer with workshop research"),
            ("Cloud backup", "Optional, via Google Play Games"),
            ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Does my golem keep working while I am away?",
             "Yes. It gathers clay for up to 8 hours while the game is closed, and workshop research makes that "
             "longer. The kiln also fills up again by itself."),
            ("Should I always equip the part with the highest numbers?",
             "Not always. Two, four or six parts of the same special clay give bonuses such as heavier blows or "
             "more health, and those can beat a stronger single part. The game shows the change in power before "
             "you choose."),
            ("What do I keep after a Great Firing?",
             "Your workshop research, charms, trial levels and gallery stay. The stage, the parts your golem "
             "wears, your clay and the kiln level start over. The Great Firing opens at stage 7-1."),
            ("Can I play Claywake offline?",
             "Yes. Claywake plays offline and needs no account. Cloud backup through Google Play Games is "
             "optional, for when you switch phones."),
            ("Is Claywake free?",
             "Yes, Claywake is free on Google Play, with optional in-app purchases. Rewarded videos are optional "
             "too, for bonuses such as extra kiln charges. There are no forced ads."),
        ],
        "cta": "Light the kiln",
        "related": ["oathdelver", "delvenomics", "cragroost"],
    },
    {
        "slug": "whirlmaul",
        "name": "Whirlmaul",
        "trailer": "RDMxBh1Em6Q",
        "full_name": "Whirlmaul: Hammer Arena",
        "package": "com.fribbegames.whirlmaul",
        "home_card": "whirlmaul",
        "seo_title": "Whirlmaul – Hammer Arena Roguelite for Android | FribbeGames",
        "meta_description": (
            "Whirlmaul is an arena roguelite for Android. Swing a heavy hammer on a chain, smash bug "
            "swarms and build a wilder weapon every run."),
        "kicker": "Arena roguelite · Android",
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
        "video": {"alt": "Whirlmaul gameplay: two hammers on chains swing through bugs in lava, mud, fire and ice arenas and hit the Magmaw boss",
                  "duration": "PT15S"},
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
            ("Genre", "Arena survival roguelite"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Offline", "Yes, plays offline"),
            ("Run length", "A few minutes"), ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("How do you control the hammer?",
             "You don't, at least not directly. You move the smith with one thumb and the hammer follows on its "
             "chain. Circling builds speed and stopping short whips it around."),
            ("How long is a run?",
             "A few minutes. One run is one arena: ten waves, a mini boss on the fifth and a big boss on the last. "
             "Beat it and the next arena opens."),
            ("What do I keep when I lose?",
             "The scrap you collected. Spend it in the Forge on permanent talents such as more damage, more health "
             "or a longer chain, or on new hammer heads. The upgrades you picked between waves last for that run."),
            ("Can I play Whirlmaul offline?",
             "Yes. The arenas, the Forge and the Daily Forge all work without a connection."),
            ("Is Whirlmaul free?",
             "Yes, Whirlmaul is free on Google Play, with a one-time purchase that removes ads. Videos are only "
             "shown when you choose a bonus: a revive, a reroll or double scrap."),
        ],
        "cta": "Grab the chain",
        "related": ["boltglide", "gold-rush", "sugar-swarm"],
    },
    {
        "slug": "quarrygrid",
        "name": "Quarrygrid",
        "trailer": "81KWVGwC7XY",
        "full_name": "Quarrygrid: Stone Block Puzzle",
        "package": "com.fribbegames.quarrygrid",
        "home_card": "quarrygrid",
        "seo_title": "Quarrygrid – Stone Block Puzzle for Android | FribbeGames",
        "meta_description": (
            "Quarrygrid is a stone block puzzle for Android. Fill a 9x9 quarry, dig up 37 fossils, "
            "rebuild giant skeletons and play 50 expeditions."),
        "kicker": "Stone block puzzle · Android",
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
        "video": {"alt": "Quarrygrid gameplay: a blasting charge clears the quarry, a combo builds up and a buried fossil is dug free",
                  "duration": "PT14S"},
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
            ("Genre", "Block puzzle"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Timers", "None"),
            ("Offline", "Yes, only the leaderboard needs a connection"), ("Cloud backup", "Optional, via Google Play Games"),
            ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("How is it different from other block puzzles?",
             "You clear 3x3 boxes as well as rows and columns, stones can carry gold, crystals or charges, and "
             "clears dig up fossils that become skeletons in your museum. There are also 50 levels with their own "
             "goals next to the endless run."),
            ("Is there a time limit?",
             "No. There are no timers in the runs or in the expeditions. A run ends when none of your stones fits."),
            ("Can I rotate the stones?",
             "Not freely. The Turn tool gives a stone a quarter turn, and you buy tools with the gold you break "
             "out of the rock."),
            ("Is Quarrygrid free?",
             "Yes, Quarrygrid is free on Google Play, with optional in-app purchases such as extra stone themes. "
             "Rewarded videos only start when you choose one, and there are no forced ads."),
        ],
        "cta": "Start digging",
        "related": ["ponderwick", "rune-razzle", "cratewhirl"],
    },
    {
        "slug": "windcairn",
        "name": "Windcairn",
        "trailer": "S3axZHg6Bqc",
        "full_name": "Windcairn: Stone Stacking Game",
        "package": "com.fribbegames.windcairn",
        "home_card": "windcairn",
        "seo_title": "Windcairn – Stone Stacking Game for Android | FribbeGames",
        "meta_description": (
            "Windcairn is a stone stacking game for Android. Balance odd rocks on windy summits, read "
            "the gusts and see how tall your cairn can stand."),
        "kicker": "Stone stacking game · Android",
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
        "video": {"alt": "Windcairn gameplay: lightning topples a tall cairn, a gull lands on the top stone, snow falls and striped stones are stacked on a red mesa",
                  "duration": "PT16S"},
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
            ("Genre", "Physics stacking game"), ("Platform", "Android phones (Google Play)"),
            ("Price", FREE_IAP), ("Ads", REWARDED), ("Offline", "Yes, plays offline"),
            ("Summits", "7, two of them in an optional pack"), ("Cloud backup", "Optional, via Google Play Games"),
            ("Language", "English"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("What is a cairn?",
             "A cairn is a pile of stones that people build as a landmark, often on a mountain top or along a "
             "trail. In Windcairn you try to build a tall one without it falling over."),
            ("How do I open more summits?",
             "Finish goals in the trail journal, such as reaching a certain height or landing several stones "
             "perfectly in a row. Two of the seven summits come with an optional pack instead."),
            ("Do all players get the same stones?",
             "In the Daily Cairn, yes: the same summit, the same stones and the same gusts for everyone. In a "
             "normal run the stones are random."),
            ("Does Windcairn need an internet connection?",
             "No. It plays offline. You only need a connection for optional things such as a rewarded video or a "
             "cloud backup."),
            ("Is Windcairn free?",
             "Yes, Windcairn is free on Google Play, with optional in-app purchases. Rewarded videos are optional "
             "too, for example to continue a run once. There are no forced ads."),
        ],
        "cta": "Try to keep it standing",
        "related": ["boltglide", "ponderwick", "cragroost"],
    },
    {
        "slug": "weatherblend",
        "kind": "app",
        "name": "WeatherMash",
        "trailer": "fZ4N8CJZ1tQ",
        "website": "https://weathermash.com/",
        "full_name": "WeatherMash: Compare Weather",
        "package": "se.fribbegames.vaderkoll",
        "home_card": "weatherblend",
        "seo_title": "WeatherMash – Compare Weather Forecasts | FribbeGames",
        "meta_description": (
            "WeatherMash is a free Android weather app that compares forecasts from up to ten sources, with a "
            "weather map and 14 days, hour by hour. Formerly WeatherBlend."),
        "kicker": "Weather forecast comparison app · Android",
        "tagline": "Different forecasts. One clearer view.",
        "intro": (
            "WeatherMash brings forecasts from several open weather services together, so you can compare "
            "their predictions and see where they agree or differ. Check the weather for your location or any "
            "city in the world, with no account needed."),
        "genres": ["Weather", "Forecast", "Utility", "Android app"],
        "accent": "#ffc48a", "glow": "#25466c",
        "features_h": 'Several forecasts in one landscape',
        "shots_h": 'A sky that follows your weather',
        "features_intro": "One app, several forecasts, and a clear picture of how sure they are.",
        "features": [
            ("Weather from multiple sources",
             "On the Now page every ridge is a weather source and the white line is their average. Ridges close "
             "together mean the forecasts agree. When they drift apart, the app tells you by how much."),
            ("A weather map",
             "See rain, temperature and wind move over the next five days, and tap a town to compare what the "
             "sources say there. Map data: Deutscher Wetterdienst, CC BY 4.0."),
            ("A 14-day outlook",
             "Plan ahead with daily temperature ranges, wind and precipitation where forecast data is available. "
             "Tap a day to open its hourly forecast."),
            ("Hour-by-hour details",
             "Follow temperature, wind and precipitation through the day, with weather symbols and sun and moon "
             "icons based on the place and time."),
            ("Interactive charts",
             "Drag across a chart to see the forecast for a specific day and time, with the average and each "
             "source's value."),
            ("Places around the world",
             "Search for cities worldwide, save favorites or use your phone's location. Forecast times follow "
             "the place's time zone."),
            ("Choose your sources and language",
             "Turn providers on or off and see their status. The app is available in 15 languages and follows "
             "your phone's settings."),
        ],
        "loop_title": "How it works",
        "loop": [
            ("Pick", "Search for a place or use your location."),
            ("Fetch", "WeatherMash asks the services that cover that place."),
            ("Blend", "The forecasts are averaged and compared."),
            ("Read", "See where sources agree, hour by hour and day by day."),
        ],
        "video": None,
        "phone_alt": "WeatherMash app: a clear night in New York, with each weather source drawn as a ridge and the average as a white line",
        "hero_alt": "WeatherMash artwork, a sunrise over layered ridges with a white forecast line",
        "screenshots": shots(
            ("agree", "See if the forecasts agree: every ridge is a weather source"),
            ("compare", "Compare weather hour by hour, with all sources on one chart"),
            ("map", "Follow rain, temperature and wind on the weather map"),
            ("14-days", "The next 14 days at a glance, each day in the colors of its weather"),
            ("sky", "A sky that follows your weather: rain over Wellington"),
            ("hourly", "Open a day and see temperature, wind and rain for every hour"),
            ("sources", "Choose your weather sources and turn each provider on or off"),
        ),
        "facts": [
            ("Type", "Weather forecast app"), ("Platform", "Android 8+ (Google Play)"),
            ("Price", "Free, no in-app purchases"), ("Ads", "Small banner ads, after consent where required"),
            ("Account", "None needed"), ("Location", "Optional"),
            ("Languages", "15, including English, Spanish, Portuguese, German, French, Italian and Swedish"),
            ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("Which weather sources does WeatherMash use?",
             "Up to ten, depending on the place: SMHI, MET Norway, FMI, ECMWF, NOAA GFS, NOAA AIGFS, DWD, DMI, "
             "NOAA NWS and Environment and Climate Change Canada."),
            ("Is WeatherMash the same app as WeatherBlend?",
             "Yes. WeatherBlend was renamed WeatherMash in January 2027. It is the same app with the same icon, and "
             "your places and settings stay when you update."),
            ("Do I need an account or location permission?",
             "No account is needed, and location permission is optional. You can search for any city instead."),
            ("How far ahead can I see the forecast?",
             "Up to 14 days where forecast data is available, with hourly detail for each day. Forecast length "
             "varies by provider and place."),
            ("Is WeatherMash free?",
             "Yes. WeatherMash is free and shows small banner ads. It has no in-app purchases."),
            ("Does agreement between sources mean the forecast is right?",
             "Not always. Some sources share the same weather models, so agreement is a good sign but not a "
             "guarantee."),
        ],
        "cta": "Check the forecast",
        "related": ["tintwell", "lumen-grove", "cratewhirl"],
    },
]
