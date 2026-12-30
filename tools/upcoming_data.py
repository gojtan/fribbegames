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
]
