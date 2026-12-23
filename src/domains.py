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


def unique_values(values):
    """Return values in order with blanks and duplicates removed."""
    unique = []
    seen = set()
    for value in values:
        if value and value not in seen:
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

    forms = ["", "".join(middle[0] for middle in middles), "".join(middles)]
    unique = []
    seen = set()
    for form in forms:
        if form not in seen:
            seen.add(form)
            unique.append(form)
    return unique


def last_name_forms(last_name):
    """Return the full last name and its initial."""
    return unique_values([last_name, last_name[0]])


def middle_forms_for_first_initial(middles):
    """Return middle forms allowed with a first initial."""
    full_middle = "".join(middles)
    middle_initials = "".join(part[0] for part in middles)
    return [
        middle
        for middle in middle_name_forms(middles)
        if middle != full_middle or middle == middle_initials
    ]


def add_candidates_for_first(candidates, first, last_name, middle_forms):
    """Append ordered candidates for one first-name form."""
    for middle in middle_forms:
        for last in last_name_forms(last_name):
            candidates.extend(
                ordered_forms(
                    first,
                    middle,
                    last,
                    last_is_initial=last != last_name,
                )
            )


def ordered_forms(first, middle, last, last_is_initial=False):
    """Return allowed orders of first, optional middle, and last name parts."""
    forms = [first + middle + last]
    if last_is_initial:
        return forms

    forms.append(last + first)
    if middle:
        forms.append(last + first + middle)
    return forms


def candidate_names(full_name, nicknames=None):
    """Return compacted name forms for TLD matching."""
    if nicknames is None:
        nicknames = load_nicknames()

    parts = name_parts(full_name)
    if len(parts) < 2:
        compacted = "".join(parts) if parts else compact_name(full_name)
        return [compacted] if compacted else []

    first_name, last_name = parts[0], parts[-1]
    middles = parts[1:-1]
    candidates = ["".join(parts)]
    first_names = first_name_variants(first_name, nicknames)
    first_initials = []
    if len(first_name) > 1 and first_name[0] not in first_names:
        first_initials.append(first_name[0])

    full_middle_forms = middle_name_forms(middles)
    initial_middle_forms = middle_forms_for_first_initial(middles)
    for first in first_names:
        add_candidates_for_first(candidates, first, last_name, full_middle_forms)
    for first_initial in first_initials:
        add_candidates_for_first(
            candidates, first_initial, last_name, initial_middle_forms
        )

    return unique_values(candidates)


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
