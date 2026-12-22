"""Load first-name nicknames from the project data files."""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "nicknames.csv"


def load_nicknames(path=DATA_FILE):
    """Return a mapping of first names to their nicknames."""
    nicknames = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            name = row["name1"].strip().lower()
            nickname = row["name2"].strip().lower()
            if name and nickname:
                nicknames.setdefault(name, []).append(nickname)
    return nicknames
