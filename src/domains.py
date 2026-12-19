"""Match compacted names against valid top-level domains."""

from tlds import load_tlds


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
