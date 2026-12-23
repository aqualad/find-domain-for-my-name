# Find domain for my name

Find domain names built from a person's name, where the top-level domain is a suffix of that name.

For example, `John Smith` can become `johnsmi.th`.

## Setup

This project uses [uv](https://docs.astral.sh/uv/) and Python 3.12+.

```bash
uv sync
```

## Usage

```bash
uv run python src/main.py "John Smith"
```

If you omit the name, the program will prompt for one.

## Testing

Run the tests once:

```bash
uv run pytest
```

Watch for file changes and rerun the tests automatically:

```bash
uv run ptw .
```
