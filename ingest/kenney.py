"""Acquire CC0 audio only from allowlisted Kenney packs at a pinned snapshot."""
import csv
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import io
import json
from pathlib import Path
import sys
import urllib.request

BASE = "https://raw.githubusercontent.com/robj1925/free-sfx-library/813cc8a0956de622a273504a2d173e1462894e3b/"
PACKS = {"kenney-impactsounds": "impact-sounds", "kenney-rpgaudio": "rpg-audio",
         "kenney-interfacesounds": "interface-sounds", "kenney-uiaudio": "ui-audio",
         "kenney-digitalaudio": "digital-audio"}


def get(path):
    with urllib.request.urlopen(BASE + path, timeout=35) as f:
        return f.read(8000000)


def run(out):
    out.mkdir(exist_ok=True, parents=True)
    table = csv.DictReader(io.StringIO(get("CATALOG.csv").decode()))
    entries = [r for r in table if r["category"] in PACKS and r["path"].endswith(".ogg")
               and r["path"].startswith("sounds/lavender-cc0-sounds/kenney_")]

    def download(row):
        name = Path(row["path"]).name
        dest = out / (row["category"] + "_" + name)
        try:
            if not dest.exists() or sha256(dest.read_bytes()).hexdigest() != row["sha256"]:
                raw = get(row["path"])
                if sha256(raw).hexdigest() != row["sha256"]:
                    raise ValueError("Digest mismatch")
                dest.write_bytes(raw)
            return dict(path=dest.name, name=name[:-4], category=row["category"],
                        sha256=row["sha256"], source="kenney", license="CC0-1.0",
                        url="https://kenney.nl/assets/" + PACKS[row["category"]])
        except (OSError, ValueError) as exc:
            print(name, type(exc).__name__, flush=True)
    with ThreadPoolExecutor(5) as pool:
        rows = [row for row in pool.map(download, entries) if row]
    (out / "index.json").write_text(json.dumps(rows, indent=1))
    print(f"Verified {len(rows)} of {len(entries)}")
    if len(rows) != len(entries):
        sys.exit(1)


if __name__ == "__main__":
    run(Path(sys.argv[1]))
