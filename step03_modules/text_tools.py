"""A small module for the other files to import. See notes section 1."""

MAX_LENGTH = 20


def clean(text: str) -> str:
    """Strip, lower-case and cut to MAX_LENGTH characters."""
    return text.strip().lower()[:MAX_LENGTH]


if __name__ == "__main__":
    # Runs with `python -m step03_modules.text_tools`, not when another file imports this one.
    print(clean("  HELLO  "))
