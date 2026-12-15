"""Render the Google Play developer page images for FribbeGames.

Output (outside the website, never deployed):
  Desktop/FribbeGamesPromo/play_developer_page/header_4096x2304.png/.jpg - header image (4096x2304)
  Desktop/FribbeGamesPromo/play_developer_page/icon_512.png          - developer icon (512x512)

The header is a 4x4 grid of the games' own key art (assets/games/<slug>/keyart.webp) with the studio cat
in the centre 2x2 cells, so the part Play keeps on phones (the middle) always shows the cat. No text in
the image, as Google recommends. Run again whenever a game's key art changes:  py tools/build_play_dev_page.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = Path.home() / "Desktop" / "FribbeGamesPromo" / "play_developer_page"
W, H = 4096, 2304
GAP = 28
RADIUS = 36
BG = (28, 34, 30)

# Order around the centre, row by row (top row, left column, right column, bottom row).
GAMES = ["delvenomics", "purrhaven", "moon-bakery", "sugar-swarm",
         "oathdelver", "lumen-grove",
         "cratewhirl", "tintwell",
         "cinderquay", "orbit-station", "gold-rush", "boltglide"]
CELLS = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (3, 1), (0, 2), (3, 2), (0, 3), (1, 3), (2, 3), (3, 3)]


def cover(im: Image.Image, w: int, h: int) -> Image.Image:
    scale = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    left, top = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((left, top, left + w, top + h))


def rounded(size: tuple[int, int], r: int) -> Image.Image:
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0] - 1, size[1] - 1), r, fill=255)
    return mask


def radial(size: tuple[int, int], inner: tuple[int, int, int], outer: tuple[int, int, int]) -> Image.Image:
    w, h = size
    small = Image.new("RGB", (64, 36))
    px = small.load()
    for y in range(36):
        for x in range(64):
            d = min(1.0, (((x - 31.5) / 32) ** 2 + ((y - 17.5) / 18) ** 2) ** 0.5)
            px[x, y] = tuple(round(inner[i] + (outer[i] - inner[i]) * d) for i in range(3))
    return small.resize((w, h), Image.BICUBIC)


def header() -> Image.Image:
    canvas = Image.new("RGB", (W, H), BG)
    cw, ch = (W - GAP * 5) // 4, (H - GAP * 5) // 4
    mask = rounded((cw, ch), RADIUS)
    for slug, (cx, cy) in zip(GAMES, CELLS):
        art = Image.open(ROOT / "assets" / "games" / slug / "keyart.webp").convert("RGB")
        tile = cover(art, cw, ch)
        canvas.paste(tile, (GAP + cx * (cw + GAP), GAP + cy * (ch + GAP)), mask)
    # Centre panel over the middle 2x2 cells: warm glow and the studio cat.
    pw, ph = cw * 2 + GAP, ch * 2 + GAP
    px0, py0 = GAP + (cw + GAP), GAP + (ch + GAP)
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).rounded_rectangle((px0 - 30, py0 - 30, px0 + pw + 30, py0 + ph + 30), RADIUS + 30, fill=170)
    shadow = shadow.filter(ImageFilter.GaussianBlur(40))
    canvas = Image.composite(Image.new("RGB", (W, H), (10, 12, 10)), canvas, shadow)
    panel = radial((pw, ph), (247, 174, 92), (96, 52, 30))
    canvas.paste(panel, (px0, py0), rounded((pw, ph), RADIUS))
    cat = Image.open(ROOT / "assets" / "fribbegamesikon.png").convert("RGBA")
    th = int(ph * 0.86)
    cat = cat.resize((round(cat.width * th / cat.height), th), Image.LANCZOS)
    glow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    cx, cy = px0 + (pw - cat.width) // 2, py0 + (ph - cat.height) // 2
    halo = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(halo).ellipse((cx - 40, cy - 20, cx + cat.width + 40, cy + cat.height + 40), fill=120)
    glow.paste((255, 236, 200, 255), (0, 0), halo.filter(ImageFilter.GaussianBlur(70)))
    out = canvas.convert("RGBA")
    out.alpha_composite(glow)
    out.alpha_composite(cat, (cx, cy))
    return out.convert("RGB")


def icon() -> Image.Image:
    size = 512
    bg = radial((size, size), (247, 174, 92), (150, 82, 40))
    cat = Image.open(ROOT / "assets" / "fribbegamesikon.png").convert("RGBA")
    th = int(size * 0.70)
    cat = cat.resize((round(cat.width * th / cat.height), th), Image.LANCZOS)
    out = bg.convert("RGBA")
    out.alpha_composite(cat, ((size - cat.width) // 2, (size - cat.height) // 2 + 8))
    return out.convert("RGB")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    h = header()
    h.save(OUT / "header_4096x2304.png", optimize=True)
    h.save(OUT / "header_4096x2304.jpg", quality=72, optimize=True, progressive=True)  # Play limit: 1 MB
    icon().save(OUT / "icon_512.png", optimize=True)
    h.resize((1024, 576), Image.LANCZOS).save(OUT / "preview_header.jpg", quality=88)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
