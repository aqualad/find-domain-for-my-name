"""Load valid top-level domains from the project data files."""

import csv
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "domains.csv"


def load_tlds(path=DATA_FILE):
    """Return the set of valid TLDs from the domains CSV file."""
    tlds = set()
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            domain = row["Domain"].strip().lstrip(".").lower()
            if domain:
                tlds.add(domain)
    return tlds
