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


def parse_name(full_name):
    """Return compacted first, middle, and last parts for a name."""
    parts = name_parts(full_name)
    if len(parts) < 2:
        compacted = "".join(parts) if parts else compact_name(full_name)
        return compacted, [], ""
    return parts[0], parts[1:-1], parts[-1]


def unique_values(values, keep_blank=False):
    """Return values in order with duplicates removed."""
    unique = []
    seen = set()
    for value in values:
        if (value or keep_blank) and value not in seen:
            seen.add(value)
            unique.append(value)
    return unique


def formal_names_by_nickname(nicknames):
    """Return a mapping of nicknames to the full first names that use them."""
    formal_names = {}
    for name, variants in nicknames.items():
        for nickname in variants:
            formal_names.setdefault(nickname, []).append(name)
    return formal_names


def first_name_variants(first_name, nicknames):
    """Return the entered first name plus nickname and formal-name variants."""
    variants = [first_name]
    variants.extend(compact_name(name) for name in nicknames.get(first_name, []))
    variants.extend(
        compact_name(name)
        for name in formal_names_by_nickname(nicknames).get(first_name, [])
    )
    return unique_values(variants)


def middle_name_forms(middles):
    """Return omitted, initial, and full forms of the middle names."""
    if not middles:
        return [""]
    return unique_values(
        ["", "".join(middle[0] for middle in middles), "".join(middles)],
        keep_blank=True,
    )


def middle_forms_for_first_initial(middles):
    """Return omitted and initial middle forms for use with a first initial."""
    forms = [""]
    if middles:
        forms.append("".join(part[0] for part in middles))
    return unique_values(forms, keep_blank=True)


def orders_with_last_name(first, middle, last_name):
    """Return allowed orders that use the full last name."""
    forms = [first + middle + last_name, last_name + first]
    if middle:
        forms.append(last_name + first + middle)
    return forms


def orders_with_last_initial(first, middle, last_initial):
    """Return the allowed order that uses a last initial after the first name."""
    return [first + middle + last_initial]


def candidates_for_first(first, last_name, middle_forms):
    """Return ordered candidates for one first-name form."""
    candidates = []
    last_initial = last_name[0]
    for middle in middle_forms:
        candidates.extend(orders_with_last_name(first, middle, last_name))
        if last_initial != last_name:
            candidates.extend(orders_with_last_initial(first, middle, last_initial))
    return candidates


def candidate_names(full_name, nicknames=None):
    """Return compacted name forms for TLD matching."""
    if nicknames is None:
        nicknames = load_nicknames()

    first_name, middles, last_name = parse_name(full_name)
    if not last_name:
        return [first_name] if first_name else []

    first_names = first_name_variants(first_name, nicknames)
    first_initials = []
    if len(first_name) > 1 and first_name[0] not in first_names:
        first_initials.append(first_name[0])

    candidates = [first_name + "".join(middles) + last_name]
    for first in first_names:
        candidates.extend(
            candidates_for_first(first, last_name, middle_name_forms(middles))
        )
    for first_initial in first_initials:
        candidates.extend(
            candidates_for_first(
                first_initial, last_name, middle_forms_for_first_initial(middles)
            )
        )
    return unique_values(candidates)


def find_domains(full_name, tlds=None, nicknames=None):
    """Return domain suggestions whose suffix is a valid TLD."""
    if tlds is None:
        tlds = load_tlds()

    matches = []
    seen = set()
    for compacted in candidate_names(full_name, nicknames):
        for index in range(1, len(compacted)):
            prefix, suffix = compacted[:index], compacted[index:]
            suggestion = f"{prefix}.{suffix}"
            if suffix in tlds and suggestion not in seen:
                seen.add(suggestion)
                matches.append(suggestion)
    return matches
