"""Find domain names whose TLD is a suffix of a person's name."""

import sys

from domains import find_domains


def main(full_name=None):
    """Look up domain suggestions for a name, prompting when none is given."""
    if full_name is None:
        full_name = input("\nWhat is your name? ")

    matches = find_domains(full_name)
    if matches:
        print(f"\nMatches for '{full_name}':")
        print("\n".join(matches))
        return matches

    print(f'\nNo matches for "{full_name}" :[')
    return False


if __name__ == "__main__":
    name = " ".join(sys.argv[1:]).strip() or None
    print(main(name))
