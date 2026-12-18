"""Verify a published tar against the checked-in progress file, including its audio."""
import hashlib
import json
from pathlib import Path
import sys
import tarfile


def check(path, expected):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != expected["sha256"]:
            raise ValueError(path)
    with tarfile.open(path, "r:") as tar:
        members = list(tar)
        if len(members) != expected["count"]:
            raise ValueError("Member count")
        for m in members:
            if not m.isfile() or m.name != Path(m.name).name:
                raise ValueError("Unsafe member")
            if hashlib.sha256(tar.extractfile(m).read()).hexdigest() != Path(m.name).stem:
                raise ValueError(m.name)
    print(path.name, len(members), "verified")


if __name__ == "__main__":
    files = json.loads((Path(__file__).parents[1] / "progress.json").read_text())
    for name in sys.argv[1:]:
        p = Path(name)
        check(p, files[p.name])
