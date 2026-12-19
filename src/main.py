"""Find domain names whose TLD is a suffix of a person's name."""

import csv
import sys
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "domains.csv"


def load_tlds(path=DATA_FILE):
    """Return the set of valid TLDs from the domains CSV file."""
    tlds = set()
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            domain = row["Domain"].strip().lstrip(".").lower()
            if domain:
                tlds.add(domain)
    return tlds


def compact_name(full_name):
    """Return a lowercase name with spaces and punctuation removed."""
    return "".join(char for char in full_name.lower() if char.isalpha())


def find_domains(full_name, tlds=None):
    """Return domain suggestions whose suffix is a valid TLD."""
    if tlds is None:
        tlds = load_tlds()

    compacted = compact_name(full_name)
    matches = []
    for index in range(1, len(compacted)):
        prefix, suffix = compacted[:index], compacted[index:]
        if suffix in tlds:
            matches.append(f"{prefix}.{suffix}")
    return matches


def main(full_name=None):
    """Look up domain suggestions for a name, prompting when none is given."""
    if full_name is None:
        full_name = input("What is your name? ")

    matches = find_domains(full_name)
    if matches:
        return "\n".join(matches)
    return f'No matches for "{full_name}" :['


if __name__ == "__main__":
    name = " ".join(sys.argv[1:]).strip() or None
    print(main(name))
