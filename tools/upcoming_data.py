"""Content for the pages of games and apps that are not out yet. Same fields as game_pages_data.GAMES, built by the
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
    {
        "slug": "notitrove",
        "kind": "app",
        "category": "UtilitiesApplication",
        "name": "Notitrove",
        "full_name": "Notitrove: Notification Log",
        "package": "se.fribbegames.notitrove",
        "home_card": "notitrove",
        "seo_title": "Notitrove – Private Notification Log for Android | FribbeGames",
        "meta_description": (
            "Notitrove is an upcoming Android app that keeps a private log of your notifications, so you can read "
            "them after they are swiped away or deleted."),
        "kicker": "Notification history app · Coming to Android",
        "tagline": "For the message you swiped away a second too soon.",
        "intro": (
            "Notitrove saves your notifications on your phone as they come in. Look back day by day, search for a word "
            "or a name, and read what a message said before it was deleted or edited."),
        "genres": ["Notifications", "Private", "Utility", "Android app"],
        "accent": "#8fe0b4", "glow": "#1c5b45",
        "features_h": "A good memory that keeps to itself",
        "shots_h": "A look inside the log",
        "features_intro": "It works quietly in the background. You only open it when something went missing.",
        "features": [
            ("Deleted and edited messages",
             "If a chat message reached your phone as a notification, its first version stays in the log, also when the "
             "sender deletes or changes it."),
            ("Search and stars",
             "Search by word, name or app, or pick a day. Star what you want to keep close, like a ticket or a door code."),
            ("It tells you when it could not save",
             "Some phones stop apps in the background. Notitrove checks itself and shows when saving was on and when "
             "it was not, with battery tips for common phone brands."),
            ("No internet access",
             "The app does not have Android's internet permission, so it cannot send your notifications anywhere. "
             "No account, no ads, and a lock if you want one."),
            ("You set the rules",
             "Choose how long notifications are kept, leave out apps you do not care about, and swipe to delete or star."),
            ("A backup you own",
             "Save everything to a file protected with your own password, and restore it on a new phone."),
        ],
        "video": None,
        "phone_alt": "Notitrove app: today's notifications listed by conversation, one marked as deleted by the sender",
        "hero_alt": "Notitrove artwork with notification cards dropping into a green tray",
        "screenshots": shots(
            ("home", "Today's notifications, with one row per conversation"),
            ("deleted", "A family chat where a deleted message can still be read"),
            ("search", "Searching the log for the word door"),
            ("report", "The report that shows whether everything is being saved"),
            ("private", "Settings with app lock, backup and how long to keep notifications"),
        ),
        "facts": [
            ("Type", "Notification history app"), ("Platform", "Android 8+"), ("Status", "In development"),
            ("Price", "Not decided yet"), ("Ads", "None"), ("Account", "None needed"),
            ("Internet access", "None"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("When does Notitrove come out?",
             "There is no release date yet. Follow the FribbeGames Discord for news. This page gets a Google Play link "
             "when the app is out."),
            ("Can it bring back notifications from before I installed it?",
             "No. The log starts when you turn it on, and only what was shown in a notification can be saved."),
            ("Who can read my notifications?",
             "Only someone who can open the app on your phone, and you can lock it. We never receive them, since the "
             "app has no internet permission."),
            ("Why are some one-time codes missing?",
             "Android 15 and later hides them from apps like this one, to protect you."),
        ],
        "cta": "Want to help test it?",
        "related": ["toodlepix", "weathermash", "ponderwick"],
    },
    {
        "slug": "toodlepix",
        "kind": "app",
        "category": "MultimediaApplication",
        "name": "Toodlepix",
        "full_name": "Toodlepix: Swipe Photo Cleaner",
        "package": "se.fribbegames.toodlepix",
        "home_card": "toodlepix",
        "seo_title": "Toodlepix – Swipe Photo Cleaner for Android | FribbeGames",
        "meta_description": (
            "Toodlepix is an upcoming Android app for tidying your gallery. Swipe to keep or remove photos, and "
            "nothing goes until you have had a last look."),
        "kicker": "Photo cleaner app · Coming to Android",
        "tagline": "Say toodle-pip to the blurry ones.",
        "intro": (
            "Toodlepix shows your photos one at a time. Swipe right to keep, left to remove. Sort a month, an album or "
            "a short round of twenty, and look everything over before anything goes."),
        "genres": ["Photos", "Gallery cleaner", "Private", "Android app"],
        "accent": "#ffb07a", "glow": "#4a2f6a",
        "features_h": "Quick to swipe, hard to regret",
        "shots_h": "From swipe to tidy",
        "features_intro": "Made for the thousands of pictures nobody gets around to sorting.",
        "features": [
            ("A last look, always",
             "Swiping only marks a photo. You see all your picks together and say yes before they move to the trash."),
            ("Months, albums and sizes",
             "Every month and album shows how many pictures are left and how much space they take."),
            ("Look-alikes and blurry shots",
             "Similar photos are shown side by side with the best one already chosen. You can always pick another."),
            ("Short rounds",
             "Twenty photos and you are done for today. Everything is saved as you go, and undo takes you back step by step."),
            ("Straight answers about space",
             "Photos in the trash still take up room, and the app says so. It checks that files are gone before "
             "it tells you they are."),
            ("No internet access",
             "The app does not have Android's internet permission, so your photos stay on your phone. No account and no ads."),
        ],
        "video": None,
        "phone_alt": "Toodlepix app: a landscape photo being swiped to the left with a red cross on it",
        "hero_alt": "Toodlepix artwork with one photo marked to remove and one to keep in front of green hills",
        "screenshots": shots(
            ("swipe", "Swiping a photo to the left to remove it"),
            ("last-look", "A last look at the picked photos before they move to the trash"),
            ("months", "The list of months, albums, look-alikes and large videos"),
            ("look-alikes", "Four similar photos with the best one marked to keep"),
            ("space", "The result: 154 MB moved to the trash, and checked"),
            ("albums", "Albums with the number of photos left and their size"),
        ),
        "facts": [
            ("Type", "Photo cleaner app"), ("Platform", "Android 8+"), ("Status", "In development"),
            ("Price", "Not decided yet"), ("Ads", "None"), ("Account", "None needed"),
            ("Internet access", "None"), ("Developer", "FribbeGames, Sweden"),
        ],
        "faq": [
            ("When does Toodlepix come out?",
             "There is no release date yet. Follow the FribbeGames Discord for news. This page gets a Google Play link "
             "when the app is out."),
            ("Can I get a photo back?",
             "On Android 11 and later, removed photos go to the trash and can be restored in your gallery app for about "
             "30 days, unless you choose to delete them for good. Android 8 to 10 has no such trash, and the app warns you first."),
            ("Does it remove copies in the cloud?",
             "Do not count on it. Backed-up copies stay until you remove them in that service."),
            ("Are my photos uploaded anywhere?",
             "No. The app has no internet permission. Look-alikes and blurry photos are found on the phone itself."),
        ],
        "cta": "Want to help test it?",
        "related": ["notitrove", "weathermash", "tintwell"],
    },
]
