"""Chat-name packager: one line in, checked and copied out."""

import json
import os
from pathlib import Path

BOUND = 140


def pick_up():
    base = Path(__file__).resolve().parent
    return (base / "entry.txt").read_text(encoding="utf-8").strip()


def looks_valid(name):
    has_text = any(c.strip() for c in name)
    under = len(name) <= BOUND
    return {"under": under, "has_text": has_text, "green": under and has_text}


def drop_off(name):
    area = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    area.mkdir(parents=True, exist_ok=True)
    (area / "entry.txt").write_text(name + "\n", encoding="utf-8")
    return area


if __name__ == "__main__":
    candidate = pick_up()
    marks = looks_valid(candidate)
    marks["chars"] = len(candidate)
    marks["kind"] = "chat title"
    if marks["green"]:
        marks["placed_at"] = str(drop_off(candidate))
    print(json.dumps(marks))
