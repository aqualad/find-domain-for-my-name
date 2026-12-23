"""Match compacted names against valid top-level domains."""

from nicknames import load_nicknames
from tlds import load_tlds


def compact_name(full_name):
    """Return a lowercase name with spaces and punctuation removed."""
    return "".join(char for char in full_name.lower() if char.isalpha())


def name_parts(full_name):
    """Return compacted whitespace-separated parts of a name."""
    return [
        part for part in (compact_name(token) for token in full_name.split()) if part
    ]


def formal_names_by_nickname(nicknames):
    """Return a mapping of nicknames to the full first names that use them."""
    formal_names = {}
    for name, variants in nicknames.items():
        for nickname in variants:
            formal_names.setdefault(nickname, []).append(name)
    return formal_names


def candidate_names(full_name, nicknames=None):
    """Return the compacted name plus nickname and full-first-name variants."""
    if nicknames is None:
        nicknames = load_nicknames()

    parts = name_parts(full_name)
    candidates = ["".join(parts)] if parts else [compact_name(full_name)]
    if len(parts) >= 2:
        first_name, rest = parts[0], "".join(parts[1:])
        for nickname in nicknames.get(first_name, []):
            candidates.append(compact_name(nickname) + rest)
        for formal_name in formal_names_by_nickname(nicknames).get(first_name, []):
            candidates.append(compact_name(formal_name) + rest)

    unique = []
    seen = set()
    for candidate in candidates:
        if candidate and candidate not in seen:
            seen.add(candidate)
            unique.append(candidate)
    return unique


def find_domains(full_name, tlds=None, nicknames=None):
    """Return domain suggestions whose suffix is a valid TLD."""
    if tlds is None:
        tlds = load_tlds()

    matches = []
    seen = set()
    for compacted in candidate_names(full_name, nicknames):
        print(f"Checking {compacted}...")
        for index in range(1, len(compacted)):
            prefix, suffix = compacted[:index], compacted[index:]
            suggestion = f"{prefix}.{suffix}"
            if suffix in tlds and suggestion not in seen:
                seen.add(suggestion)
                matches.append(suggestion)
    return matches
