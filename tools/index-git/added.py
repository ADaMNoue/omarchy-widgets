"""The day each published entry was added, as "<path><tab><day>" lines for tools/index-git/git.

    python3 tools/index-git/added.py <folder with the published index.json, faces.json, ...>

A catalog that's missing or unreadable is left out, and git is asked about its entries again.
"""
import json
import re
import sys
from pathlib import Path

KINDS = {"index": "widget", "faces": "face", "apps": "app", "panels": "panel", "wallpapers": "wallpaper"}

for name, kind in KINDS.items():
    try:
        catalog = json.loads((Path(sys.argv[1]) / f"{name}.json").read_text())
        for e in catalog[f"{kind}s"]:
            if re.fullmatch(r"\d{4}-\d\d-\d\d", e.get("added") or ""):
                print(f"{kind}s/{e['id']}/{kind}.owl\t{e['added']}")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as err:
        print(f"{name}.json: {err!r}, so git looks its entries up", file=sys.stderr)
