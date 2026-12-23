---
name: Missing advanced scenarios
overview: Three advanced scenarios are already implemented. The remaining work is optional middle names, name reordering, and initializing, generated as combined name forms before TLD matching.
todos:
  - id: expand-candidate-generation
    content: Generate middle-name, reordered, and initialized name forms in src/domains.py
    status: pending
  - id: add-scenario-tests
    content: Add tests for middle-name combinations, reordering, and initializing
    status: pending
  - id: run-pytest
    content: Run pytest and confirm existing plus new scenario tests pass
    status: pending
isProject: false
---

# Missing advanced scenarios

## Already implemented

- Multiple TLDs: [`src/domains.py`](src/domains.py) returns every valid suffix split, so `Jay Hribar` yields both `jayhri.bar` and `jayhrib.ar`.
- First-name nicknames: `Alexander Box` also searches `Alex` and `Al`.
- Reverse nicknames: `Alex Box` also searches full first names such as `Alexander`.

## Missing

[`src/domains.py`](src/domains.py) currently builds candidates from the entered name as one compacted string, then nickname variants of the first token plus everything after it. It does not implement:

- Optional middle name: `John David Doe`, `John Doe`, `John D Doe`
- Reordering: `{last}{first}` and `{last}{first}{middle}`, with the middle name never before the first name
- Initializing: `{first_initial}{middle_initial?}{last}`, `{first}{last_initial}`, and combinations such as `bdodd`, `bkdodd`, `brooklynd`, `doddb`, `doddbk`, `doddbrookk`

## Implementation

Keep TLD matching in `find_domains()`. Expand candidate generation so each search string is a name form, then match suffixes as today.

Parse the name into `first`, optional `middle` tokens, and `last`. A two-part name has no middle. Extra tokens between first and last are treated as middle names.

For each form, choose:

- First name: the entered first name, its nicknames, full names that use it as a nickname, or the first initial
- Middle: omitted, initial, or full, when a middle name exists
- Last name: full last name or last initial
- Order: `first [middle] last`, `last first`, or `last first [middle]`

The middle name is never placed before the first name. Initials are not nickname-expanded, because `Alex` and `Alexander` share the same initial.

Deduplicate compacted candidates, keep the existing `Checking {compacted}...` output, and leave [`src/main.py`](src/main.py) result formatting unchanged.

```mermaid
flowchart TD
  inputName[Input name] --> parseParts[Parse first middle last]
  parseParts --> firstVariants[First name nicknames and initials]
  firstVariants --> middleForms[Middle omitted initial or full]
  middleForms --> lastForms[Last full or initial]
  lastForms --> orders[Allowed name orders]
  orders --> tldMatch[Match TLD suffixes]
```

## Tests

Add cases in [`tests/test_main.py`](tests/test_main.py) that `candidate_names()` or `main()` searches the documented forms:

- `John David Doe` includes `johndaviddoe`, `johndoe`, and `johnddoe`
- Reordering includes a last-first form such as `doejohn`
- `Brooklyn Keep Dodd` includes `bdodd`, `bkdodd`, `brooklynd`, `doddb`, `doddbk`, and `doddbrookk`

Assert on generated candidates where a form may not produce a TLD hit. Keep existing `assertIn` suggestion tests.

## Out of scope

No UI changes. No new data files. Nickname CSV loading stays as it is.
