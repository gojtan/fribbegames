"""Check news.json, the messages our games and WeatherBlend show without an update.

    python tools/check_news.py [file]

Run it before every push: an app silently skips a message with a mistake in it. A message:

    {
      "id": "newyear-2027",              unique, never reused: each player sees an id once
      "apps": ["delvenomics"],           app ids (see APPS), or ["*"] for all of them
      "title": "Happy New Year!",        max 60 characters
      "text": "Thanks for playing!",     max 600 characters, \\n = new line
      "button": "Join Discord",          optional, max 24 characters, needs "url"
      "url": "https://fribbegames.se/discord",   only fribbegames.se or play.google.com/store
      "button2": "Our other games",      optional second link, needs "url2" and the first one
      "url2": "https://play.google.com/store/apps/dev?id=8385019730974479116",
      "from": "2026-12-31",              optional, first day (UTC)
      "until": "2027-01-07",             optional, last day (UTC)
      "min_version": "1.1.4",            optional, also "max_version"
      "tr": {"sv": {"title": "...", "text": "...", "button": "..."}},   optional, for translated apps
      "draft": true                      optional: only shown in the editor and debug builds
    }

The first message in the list that fits is shown, at most one per session, never in the first session.
Pages caches the file for about 10 minutes.
"""
import datetime
import json
import re
import sys
from pathlib import Path

APPS = {
    "boltglide", "cinderquay", "claywake", "cragroost", "cratewhirl", "delvenomics", "goldrushhook", "lanternalley",
    "lumengrove", "moonbakery", "oathdelver", "orbitstation", "ponderwick", "prismdocks", "purrhaven", "quarrygrid",
    "runerazzle", "sporehaul", "stormskift", "sugarswarm", "tintwell", "weatherblend", "whirlmaul", "windcairn",
}
KEYS = {"id", "apps", "title", "text", "button", "url", "button2", "url2", "from", "until", "min_version", "max_version", "tr", "draft"}
LIMITS = {"title": 60, "text": 600, "button": 24, "button2": 24}
HOSTS = ("https://fribbegames.se/", "https://play.google.com/store/")
MAX_BYTES = 65536


def check_texts(texts: dict, where: str, required: bool) -> list[str]:
    errors = []
    for key, limit in LIMITS.items():
        value = texts.get(key)
        if value is None:
            if required and not key.startswith("button"):
                errors.append(f"{where}: {key} is missing")
        elif not isinstance(value, str) or not value.strip():
            errors.append(f"{where}: {key} must be a text")
        elif len(value) > limit:
            errors.append(f"{where}: {key} is {len(value)} characters, max {limit}")
    return errors


def check(raw: bytes) -> list[str]:
    if len(raw) > MAX_BYTES:
        return [f"the file is {len(raw)} bytes, max {MAX_BYTES}"]
    try:
        data = json.loads(raw.decode("utf-8"))
    except ValueError as error:
        return [f"not valid JSON: {error}"]
    if not isinstance(data, dict) or not isinstance(data.get("messages"), list):
        return ['the file must be {"messages": [...]}']
    errors, ids = [], set()
    for number, message in enumerate(data["messages"], 1):
        if not isinstance(message, dict):
            errors.append(f"message {number}: must be an object")
            continue
        name = message.get("id")
        where = f"message {number} ({name})"
        if not isinstance(name, str) or not name:
            errors.append(f"{where}: id is missing")
        elif name in ids:
            errors.append(f"{where}: the id is used twice")
        else:
            ids.add(name)
        errors += [f"{where}: unknown key {key}" for key in message if key not in KEYS]
        apps = message.get("apps")
        if not isinstance(apps, list) or not apps:
            errors.append(f'{where}: apps must be a list, e.g. ["delvenomics"] or ["*"]')
        else:
            errors += [f"{where}: unknown app {app}" for app in apps if app != "*" and app not in APPS]
        errors += check_texts(message, where, True)
        for n in ("", "2"):
            if (f"button{n}" in message) != (f"url{n}" in message):
                errors.append(f"{where}: button{n} and url{n} belong together")
            if f"url{n}" in message and not str(message[f"url{n}"]).startswith(HOSTS):
                errors.append(f"{where}: url{n} must start with {' or '.join(HOSTS)}")
        if "button2" in message and "button" not in message:
            errors.append(f"{where}: button2 needs a first button")
        days = {}
        for key in ("from", "until"):
            if key in message:
                try:
                    if len(message[key]) != 10:
                        raise ValueError
                    days[key] = datetime.date.fromisoformat(message[key])
                except (TypeError, ValueError):
                    errors.append(f"{where}: {key} must be a date like 2027-01-07")
        if len(days) == 2 and days["from"] > days["until"]:
            errors.append(f"{where}: from is after until")
        for key in ("min_version", "max_version"):
            if key in message and not re.fullmatch(r"\d+(\.\d+){1,2}", str(message[key])):
                errors.append(f"{where}: {key} must be like 1.1.4")
        if "draft" in message and not isinstance(message["draft"], bool):
            errors.append(f"{where}: draft must be true or false")
        translations = message.get("tr", {})
        if not isinstance(translations, dict):
            errors.append(f"{where}: tr must be an object")
        else:
            for language, texts in translations.items():
                if isinstance(texts, dict):
                    errors += check_texts(texts, f"{where} {language}", False)
                else:
                    errors.append(f"{where}: tr.{language} must be an object")
    return errors


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "news.json"
    problems = check(path.read_bytes())
    for problem in problems:
        print("ERROR", problem)
    print("OK" if not problems else f"{len(problems)} problem(s)")
    sys.exit(1 if problems else 0)
