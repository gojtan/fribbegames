"""Copy and convert store art from the game projects into assets/games/<slug>/.

Reads each game's own store material on this PC (screenshots, feature graphic, icon) and writes
web-sized files: screenshots as WebP, a soft blurred hero background, a 1200x630 share image and a
small icon. Gameplay loops (gameplay.mp4 + gameplay-poster.webp) are cut separately with ffmpeg from
the raw promo captures in Desktop/FribbeGamesPromo/_work_*/; see the README note in build_game_pages.py.

Run from the repository root (needs Pillow):
    py tools/build_game_media.py [slug ...]
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
DESK = Path.home() / "Desktop"

# slug: (screenshot folder, [screenshot file names in store order], feature graphic, icon, phone still or None)
SOURCES = {
    "prism-docks": ("Prism Docks/assets/branding/screenshots",
                    ["01_route_the_cargo", "02_match_the_gate", "03_lantern_gates", "04_250_puzzles", "05_dye_pools",
                     "06_beat_the_clock", "07_daily_cargo"],
                    "Prism Docks/assets/branding/feature_graphic.png", "Prism Docks/assets/icons/icon_512.png", None),
    "lantern-alley": ("LanternAlley/assets/branding/screenshots",
                      ["01_title", "02_alley", "03_grill", "04_wok", "05_crepe", "06_menu", "07_results", "08_decor"],
                      "LanternAlley/assets/branding/feature_graphic.png", "LanternAlley/assets/icons/icon_512.png",
                      None),
    "cratewhirl": ("CrateWhirl/assets/branding/store/screenshots",
                   ["01_routes", "02_puzzles", "03_stars", "04_depot", "05_neighbors", "06_journey", "07_modes", "08_style"],
                   "CrateWhirl/assets/branding/store/feature_graphic.png", "CrateWhirl/assets/icons/icon_512.png", None),
    "oathdelver": ("Oathdelver/assets/branding/screenshots",
                   ["01_oaths", "02_horde", "03_descent", "04_classes", "05_regions", "06_build", "07_forge", "08_mounts"],
                   "Oathdelver/assets/branding/feature_graphic.png", "Oathdelver/icon_512x512.png", None),
    "rune-razzle": ("RuneRazzle/assets/branding/store/screenshots",
                    ["01_burst", "02_calm", "03_specials", "04_cascade", "05_goals", "06_levels", "07_chests"],
                    None, "RuneRazzle/assets/branding/rune_cascade_icon.png",
                    "RuneRazzle/assets/branding/store/raw/cascade_a.png"),
    "moon-bakery": ("MoonBakery/assets/branding/store/screenshots",
                    ["01_tap", "02_galaxy", "03_comets", "04_aliens", "05_lab", "06_supernova", "07_style"],
                    "MoonBakery/store/feature_graphic_1024x500.png", "MoonBakery/store/icon_512.png", None),
    "lumen-grove": ("LumenGrove/store/screenshots",
                    ["01_garden", "02_spirits", "03_journeys", "04_stars", "05_festivals", "06_eclipse", "07_style"],
                    "LumenGrove/store/feature_graphic_1024x500.png", "LumenGrove/store/icon_512.png", None),
    "sugar-swarm": ("SugarSwarm/assets/branding/screenshots",
                    ["01_battle", "02_towers", "03_boss", "04_worlds", "05_endless", "06_talents", "07_skins", "08_victory"],
                    "SugarSwarm/assets/branding/feature_graphic.png", "SugarSwarm/assets/icons/icon_512.png", None),
    "purrhaven": ("Purrhaven/assets/branding/store/screenshots",
                  ["01_merge", "02_cafe", "03_cats", "04_guests", "05_rooms", "06_recipes", "07_memories"],
                  "Purrhaven/assets/branding/store/feature_graphic.png",
                  "Purrhaven/assets/branding/store/icon_512.png", None),
    "gold-rush": ("GoldRushHook/assets/branding/screenshots",
                  ["01_haul", "02_moving", "03_bonus", "04_trail", "05_upgrades", "06_album"],
                  "GoldRushHook/assets/branding/feature_graphic.png", "GoldRushHook/assets/branding/icon_512.png", None),
    "tintwell": ("Tintwell/assets/branding/store/screenshots",
                 ["01_paintings", "02_photos", "03_detail", "04_gallery", "05_complete", "06_pace"],
                 "Tintwell/assets/branding/store/feature_graphic.png", "Tintwell/assets/branding/store/icon_512.png", None),
    "orbit-station": ("OrbitStation/assets/branding/store/screenshots",
                      ["01_station", "02_comet", "03_trade", "04_upgrade", "05_research", "06_warp"],
                      "OrbitStation/assets/branding/store/banner_1024x500.png",
                      "OrbitStation/assets/branding/store/icon_512.png", None),
    "cinderquay": ("Cinderquay/assets/branding/screenshots",
                   ["01_volcano_islands", "02_bottleneck", "03_workshop", "04_market_tides", "05_managers",
                    "06_chart_room", "07_set_sail", "08_events"],
                   "Cinderquay/assets/branding/feature_graphic.png", "Cinderquay/assets/icons/icon_512.png",
                   "Cinderquay/assets/branding/screenshots/raw/01_islands.png"),
    "boltglide": ("Boltglide/assets/branding/screenshots",
                  ["01_fly", "02_ship", "03_guardian", "04_zones", "05_platforms", "06_levels"],
                  "Boltglide/assets/branding/feature_graphic_1024x500.png", "Boltglide/assets/branding/icon_512.png", None),
    "ponderwick": ("Ponderwick/assets/branding/screenshots",
                   ["01_daily_set", "02_kindred", "03_inkblot", "04_bridgework", "05_thread", "06_waterworks",
                    "07_curio", "08_cabinet"],
                   "Ponderwick/assets/branding/feature_graphic.png", "Ponderwick/assets/icons/icon_512.png", None),
    "cragroost": ("Cragroost/assets/branding/screenshots",
                  ["01_cliff_village", "02_neighbours", "03_lift", "04_cable_car", "05_summit", "06_night",
                   "07_wishes", "08_new_cliff"],
                  "Cragroost/assets/branding/feature_graphic.png", "Cragroost/assets/icons/icon_512.png", None),
    "claywake": ("Claywake/assets/branding/screenshots",
                 ["1_evolution", "2_new_part", "3_boss", "4_clay_set", "5_gallery", "6_kiln", "7_idle"],
                 "Claywake/assets/branding/feature_graphic.png", "Claywake/assets/icons/icon_512.png", None),
    "weathermash": ("WeatherBlend/store/screenshots",
                     ["01_agree", "02_compare", "03_map", "04_14_days", "05_sky", "06_hourly", "07_sources"],
                     "WeatherBlend/store/feature_graphic.png", "WeatherBlend/WeatherMash-icon-512x512.png",
                     "WeatherBlend/store/raw/now.png"),
    "whirlmaul": ("Whirlmaul/store/screenshots",
                  ["01_swing", "02_lava", "03_boss", "04_upgrades", "05_crystal", "06_heads", "07_daily"],
                  "Whirlmaul/store/feature_1024x500.png", "Whirlmaul/store/icon_512.png",
                  None),
    "quarrygrid": ("Quarrygrid/store/screenshots",
                   ["01_clear", "02_blast", "03_expeditions", "04_museum", "05_combo", "06_deep", "07_daily",
                    "08_stones"],
                   "Quarrygrid/store/feature_1024x500.png", "Quarrygrid/store/icon_512.png",
                   None),
    "windcairn": ("Windcairn/assets/branding/screenshots",
                  ["01_storm", "02_gull", "03_snow", "04_journal", "05_desert", "06_stones", "07_whirl"],
                  "Windcairn/assets/branding/feature_graphic.png", "Windcairn/assets/icons/icon_512.png",
                  None),
    "notitrove": ("Notitrove/store/screenshots", ["01_home", "02_deleted", "03_search", "04_report", "05_private"],
                  "Notitrove/store/feature_graphic.png", "Notitrove/store/icon.png", "Notitrove/store/phone.png"),
    "toodlepix": ("PhotoSwipe/store/screenshots",
                  ["01_swipe", "02_last_look", "03_months", "04_look_alikes", "05_space", "06_albums"],
                  "PhotoSwipe/store/feature_graphic.png", "PhotoSwipe/store/icon.png", "PhotoSwipe/store/phone.png"),
}


def web_name(stem: str) -> str:
    """01_volcano_islands -> volcano-islands"""
    return stem.split("_", 1)[1].replace("_", "-")


def fit(img: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Scale and center-crop to exactly size."""
    w, h = size
    scale = max(w / img.width, h / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    left, top = (img.width - w) // 2, (img.height - h) // 2
    return img.crop((left, top, left + w, top + h))


def build(slug: str) -> None:
    folder, shots, feature, icon, still = SOURCES[slug]
    out = ROOT / "assets" / "games" / slug
    out.mkdir(parents=True, exist_ok=True)
    first = None
    for stem in shots:
        img = Image.open(DESK / folder / f"{stem}.png").convert("RGB")
        first = first or img
        size = (960, 540) if img.width > img.height else (540, 960)
        img.resize(size, Image.LANCZOS).save(out / f"{web_name(stem)}.webp", "WEBP", quality=80, method=6)
    art = Image.open(DESK / feature).convert("RGB") if feature else first
    # Hero background: soft and dark, so the art sets the mood but its logo text never competes with the H1.
    bg = ImageEnhance.Brightness(fit(art, (960, 540)).filter(ImageFilter.GaussianBlur(20))).enhance(0.8)
    bg.save(out / "hero-bg.webp", "WEBP", quality=70, method=6)
    # Share image for social cards.
    og = fit(art, (1200, 630)) if feature else fit(first, (1200, 630))
    og.save(out / "og.jpg", "JPEG", quality=85, optimize=True, progressive=True)
    if feature:
        art.save(out / "keyart.webp", "WEBP", quality=82, method=6)
    Image.open(DESK / icon).convert("RGB").resize((192, 192), Image.LANCZOS).save(out / "icon.webp", "WEBP", quality=85)
    if still:
        Image.open(DESK / still).convert("RGB").resize((540, 960), Image.LANCZOS).save(
            out / "phone.webp", "WEBP", quality=80, method=6)
    print("media", slug)


def main() -> None:
    for slug in sys.argv[1:] or SOURCES:
        build(slug)


if __name__ == "__main__":
    main()
