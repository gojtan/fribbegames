"""Tell Bing and the other IndexNow search engines which pages are new or changed (Google does not take part).

    python tools/indexnow.py <git ref>          list the pages changed since that commit, send nothing
    python tools/indexnow.py <git ref> --send   send them

Run it after the push is live, with the last commit before the change as ref (for example HEAD~1). Only pages in
sitemap.xml are sent. The key is public by design: <key>.txt in the site root proves that we own the domain.
To replace it, put a new <key>.txt there and delete the old one.
"""
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://fribbegames.se"
ENDPOINT = "https://api.indexnow.org/indexnow"


def find_key() -> str:
    keys = [f.stem for f in ROOT.glob("*.txt")
            if re.fullmatch(r"[0-9a-f]{32}", f.stem) and f.read_text(encoding="utf-8").strip() == f.stem]
    if len(keys) != 1:
        raise SystemExit(f"expected one key file in the site root, found {len(keys)}")
    return keys[0]


def changed_pages(ref: str) -> list[str]:
    diff = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", ref, "HEAD", "--", "*.html"],
                          capture_output=True, text=True, check=True).stdout.split()
    changed = {f"{SITE}/" + re.sub(r"(^|/)index\.html$", r"\1", f) for f in diff}
    listed = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
    return [url for url in listed if url in changed]


def status(request: "urllib.request.Request | str") -> tuple[int, str]:
    try:
        with urllib.request.urlopen(request, timeout=20) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as err:
        return err.code, err.read().decode("utf-8", "replace")


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "--send"]
    if len(args) != 1:
        raise SystemExit(__doc__)
    key, urls = find_key(), changed_pages(args[0])
    print("\n".join(urls) or "no changed pages")
    print(len(urls), "pages")
    if "--send" not in sys.argv or not urls:
        return
    key_url = f"{SITE}/{key}.txt"
    code, text = status(key_url)
    if code != 200 or text.strip() != key:
        raise SystemExit(f"the key file is not live yet (HTTP {code}): nothing sent")
    for url in urls:
        if status(url)[0] != 200:
            raise SystemExit(f"{url} is not live: nothing sent")
    body = json.dumps({"host": SITE.split("//")[1], "key": key, "keyLocation": key_url, "urlList": urls}).encode()
    code, text = status(urllib.request.Request(
        ENDPOINT, body, {"Content-Type": "application/json; charset=utf-8"}))
    print("IndexNow answered", code, {200: "OK", 202: "accepted, key check pending"}.get(code, text[:300]))
    if code not in (200, 202):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
