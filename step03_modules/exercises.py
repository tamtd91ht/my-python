"""Exercise 0 is solved as a model. Replace each `raise NotImplementedError` with your own code.

Some exercises need an import: add it at the top of this file, below this docstring.
"""

from pathlib import Path


def first_line(path: Path, default: str = "") -> str:
    """Exercise 0 (solved): return the first line of a file, or default when the file does not exist.

    first_line(Path("names.txt")) -> "an"
    """
    try:
        with path.open(encoding="utf-8") as file:
            return file.readline().strip()
    except FileNotFoundError:
        return default


def clean_all(names: list[str]) -> list[str]:
    """Exercise 1: apply clean() from step03_modules/text_tools.py to every name. Import it, do not copy it.

    clean_all([" An ", "BINH"]) -> ["an", "binh"]
    """
    raise NotImplementedError


def to_int(text: str, default: int = 0) -> int:
    """Exercise 2: convert text to an int, or return default when it is not a number.

    to_int("12") -> 12
    to_int("abc", 5) -> 5
    """
    raise NotImplementedError


def require_key(config: dict[str, str], key: str) -> str:
    """Exercise 3: return config[key], or raise ConfigError when the key is missing or its value is "".

    Import ConfigError from step03_modules/errors.py. The message must contain the key.

    require_key({"host": "a"}, "host") -> "a"
    require_key({"host": "a"}, "port") -> raises ConfigError("Missing key: port")
    """
    raise NotImplementedError


def read_lines(path: Path) -> list[str]:
    """Exercise 4: return the lines of a UTF-8 file, stripped, without the blank ones.

    A file holding "an\\n\\n binh \\n" -> ["an", "binh"]
    """
    raise NotImplementedError


def write_lines(path: Path, lines: list[str]) -> None:
    """Exercise 5: write each line to a UTF-8 file, followed by "\\n". Replace the old content.

    write_lines(path, ["an", "binh"]) -> the file holds "an\\nbinh\\n"
    """
    raise NotImplementedError


def load_config(path: Path) -> dict[str, str]:
    """Exercise 6: read a JSON file into a dict.

    Raise ConfigError when the file does not exist or is not valid JSON, keeping the original
    exception as the cause (`raise ... from exc`).

    A file holding '{"host": "a"}' -> {"host": "a"}
    """
    raise NotImplementedError
