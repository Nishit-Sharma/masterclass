#!/usr/bin/env python3
"""Find free photos, CC0 or public domain, with no account: Wikimedia Commons first, then Openverse.

    find_photos.py "california house" [--count 6] [--out DIR]

Saves wide photos and a sources.tsv (file, title, licence, page). Search the plain noun, or noun and place, then open
every photo: search words often match a sign or a map. Exit codes: 0 found some, 1 found none, 2 did not run.
"""
import argparse, json, re, sys, urllib.parse, urllib.request
from pathlib import Path

AGENT = {"User-Agent": "photo-finder/1.0"}
FREE = re.compile(r"^(cc0|public domain|pd\b|pdm|no restrictions)", re.I)
KINDS = {b"\xff\xd8\xff": ".jpg", b"\x89PN": ".png", b"RIF": ".webp"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=AGENT), timeout=30).read()


def commons(words):
    query = dict(action="query", format="json", generator="search", gsrnamespace=6, gsrlimit=50,
                 gsrsearch=f"{words} haslicense:unrestricted filetype:bitmap",
                 prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=1600)
    found = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(query)))
    if "error" in found:
        raise RuntimeError(found["error"].get("info", "search failed"))
    for page in sorted(found.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 0)):
        info = page["imageinfo"][0]
        licence = info["extmetadata"].get("LicenseShortName", {}).get("value", "")
        yield info["width"], info["height"], info["thumburl"], page["title"], licence, info["descriptionurl"]


def openverse(words):
    query = dict(q=words, license="cc0,pdm", category="photograph", aspect_ratio="wide", page_size=20)
    for x in json.loads(get("https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(query)))["results"]:
        yield x.get("width") or 0, x.get("height") or 0, x["url"], x.get("title") or "untitled", x["license"], x["foreign_landing_url"]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("words")
    p.add_argument("--count", type=int, default=6)
    p.add_argument("--out", type=Path, default=Path("photos"))
    a = p.parse_args()
    name = re.sub(r"\W+", "-", a.words).strip("-").lower()
    if not name:
        p.error("say what the photo should show")
    try:
        a.out.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        p.error(f"cannot use --out: {e}")
    first = 1
    while any(a.out.glob(f"{name}-{first}.*")):
        first += 1
    rows, answered, lost = [], 0, 0
    for source in (commons, openverse):
        try:
            found = list(source(a.words))
            answered += 1
        except Exception as e:
            print(f"{source.__name__} did not answer: {e}", file=sys.stderr)
            continue
        for wide, high, url, title, licence, page in found:
            if len(rows) >= a.count:
                break
            if wide < 1200 or wide < high or not FREE.match(licence):
                continue
            try:
                body = get(url)
                ext = KINDS[body[:3]]
            except Exception as e:
                lost += 1
                print(f"skipped {title}: {e}", file=sys.stderr)
                continue
            at = a.out / f"{name}-{first + len(rows)}{ext}"
            at.write_bytes(body)
            rows.append((at.name, re.sub(r"\s+", " ", title), licence, page))
            print(" | ".join((str(at),) + rows[-1][1:]))
    if rows:
        with open(a.out / "sources.tsv", "a", encoding="utf-8") as f:
            f.writelines("\t".join(r) + "\n" for r in rows)
        return 0
    if lost or answered < 2:
        print("NOT SEARCHED fully: a source or a download failed. This does not mean there are no photos.", file=sys.stderr)
        return 2
    print("None found. Try a plainer noun.")
    return 1


sys.exit(main())
