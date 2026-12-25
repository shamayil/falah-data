"""Run this after changing a file: python3 index.py "what changed"

It raises the version of every changed file in index.json. The app downloads only files with a higher version.
"""
import hashlib, json, sys

TITLES = {"acju.json": "Sri Lanka timetable", "qatar.json": "Qatar timetable", "duas.json": "Dua list", "guides.json": "Umrah, janazah and kids guides"}
note = sys.argv[1] if len(sys.argv) > 1 else ""
try:
    old = json.load(open("index.json"))["files"]
except FileNotFoundError:
    old = {}
files = {}
for name, title in TITLES.items():
    data = open(name, "rb").read()
    json.loads(data)
    sha = hashlib.sha256(data).hexdigest()
    was = old.get(name)
    files[name] = was if was and was["sha"] == sha else {"v": was["v"] + 1 if was else 1, "sha": sha, "size": len(data), "title": title, "note": note if was else ""}
    print(name, files[name]["v"])
json.dump({"files": files}, open("index.json", "w"), indent=1)
