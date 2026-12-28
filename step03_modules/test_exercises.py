import json
from pathlib import Path

import pytest

from step03_modules.errors import ConfigError
from step03_modules.exercises import clean_all, first_line, load_config, read_lines, require_key, to_int, write_lines

# tmp_path is an empty folder that pytest creates for each test.


def test_first_line(tmp_path: Path) -> None:
    path = tmp_path / "names.txt"
    path.write_text("an\nbinh\n", encoding="utf-8")
    assert first_line(path) == "an"
    assert first_line(tmp_path / "missing.txt", "none") == "none"


def test_clean_all() -> None:
    assert clean_all([" An ", "BINH"]) == ["an", "binh"]
    assert clean_all(["A" * 30]) == ["a" * 20], "clean() cuts long text: call it instead of rewriting it"
    assert clean_all([]) == []


def test_to_int() -> None:
    assert to_int("12") == 12
    assert to_int(" 7 ") == 7
    assert to_int("abc", 5) == 5
    assert to_int("") == 0
    assert to_int("0", 5) == 0, "0 is a valid number, not a reason to use the default"


def test_require_key() -> None:
    assert require_key({"host": "a"}, "host") == "a"
    with pytest.raises(ConfigError, match="port"):
        require_key({"host": "a"}, "port")
    with pytest.raises(ConfigError, match="host"):
        require_key({"host": ""}, "host")


def test_read_lines(tmp_path: Path) -> None:
    path = tmp_path / "names.txt"
    path.write_text("an\n\n binh \n   \nHuế\n", encoding="utf-8")
    assert read_lines(path) == ["an", "binh", "Huế"]
    with pytest.raises(FileNotFoundError):
        read_lines(tmp_path / "missing.txt")


def test_write_lines(tmp_path: Path) -> None:
    path = tmp_path / "out.txt"
    write_lines(path, ["an", "Huế"])
    assert path.read_text(encoding="utf-8") == "an\nHuế\n"
    write_lines(path, ["chi"])
    assert path.read_text(encoding="utf-8") == "chi\n", "the old content must be replaced"
    write_lines(path, [])
    assert path.read_text(encoding="utf-8") == ""


def test_load_config(tmp_path: Path) -> None:
    path = tmp_path / "config.json"
    path.write_text('{"host": "Huế"}', encoding="utf-8")
    assert load_config(path) == {"host": "Huế"}

    with pytest.raises(ConfigError) as missing:
        load_config(tmp_path / "missing.json")
    assert isinstance(missing.value.__cause__, FileNotFoundError), "use `raise ... from exc`"

    path.write_text("{broken", encoding="utf-8")
    with pytest.raises(ConfigError) as broken:
        load_config(path)
    assert isinstance(broken.value.__cause__, json.JSONDecodeError), "use `raise ... from exc`"
