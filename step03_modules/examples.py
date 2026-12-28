"""Run with: python -m step03_modules.examples"""

import json
import tempfile
from pathlib import Path

from step03_modules import text_tools
from step03_modules.errors import ConfigError
from step03_modules.text_tools import clean


def import_demo() -> None:
    print(clean("  VIP "))  # imported by name
    print(text_tools.clean("  VIP "), text_tools.MAX_LENGTH)  # through the module


def try_demo(text: str) -> None:
    try:
        number = int(text)
    except ValueError as exc:
        print("except:", exc)
    else:
        print("else: no error, number =", number)
    finally:
        print("finally: always runs")


def check_age(age: int) -> int:
    if age < 0:
        raise ValueError(f"age must not be negative: {age}")
    return age


def raise_demo() -> None:
    try:
        check_age(-1)
    except ValueError as exc:
        print(type(exc).__name__, "-", exc)


def chain_demo() -> None:
    try:
        try:
            json.loads("{broken")
        except json.JSONDecodeError as exc:
            raise ConfigError("config is not valid JSON") from exc
    except ConfigError as exc:
        print(exc, "| cause:", type(exc.__cause__).__name__)


def file_demo() -> None:
    with tempfile.TemporaryDirectory() as folder:  # the folder is deleted at the end of the block
        path = Path(folder) / "names.txt"

        with path.open("w", encoding="utf-8") as file:
            file.write("an\n")
            file.write("binh\n")

        with path.open(encoding="utf-8") as file:
            for line in file:
                print(repr(line), "->", repr(line.strip()))

        print(repr(path.read_text(encoding="utf-8")))
        print(path.name, path.suffix, path.exists())


def json_demo() -> None:
    user = {"name": "An", "age": 20, "city": None}
    text = json.dumps(user)
    print(text)
    print(json.loads(text)["age"] + 1)


def main() -> None:
    print("--- import_demo")
    import_demo()
    print("--- try_demo")
    try_demo("12")
    try_demo("abc")
    for demo in (raise_demo, chain_demo, file_demo, json_demo):
        print(f"--- {demo.__name__}")
        demo()


if __name__ == "__main__":
    main()
