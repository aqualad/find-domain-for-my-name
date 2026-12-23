"""Find domain names whose TLD is a suffix of a person's name."""

import sys

from domains import candidate_names, find_domains


def main(full_name=None):
    """Look up domain suggestions for a name, prompting when none is given."""
    if full_name is None:
        full_name = input("\nWhat is your name? ")

    for compacted in candidate_names(full_name):
        print(f"Checking {compacted}...")

    matches = find_domains(full_name)
    if matches:
        return "\n".join(matches)
    return f'No matches for "{full_name}" :['


if __name__ == "__main__":
    name = " ".join(sys.argv[1:]).strip() or None
    print(main(name))
