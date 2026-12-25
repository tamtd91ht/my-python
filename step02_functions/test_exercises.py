from step02_functions.exercises import add_tag, build_id, clean_tags, drop_none, long_words, score_map, top_ids


def test_long_words() -> None:
    assert long_words(["an", "binh"], 3) == ["BINH"]


def test_clean_tags() -> None:
    assert clean_tags([" VIP ", "", "New"]) == ["vip", "new"]
    assert clean_tags(["   "]) == [], "a tag made of spaces is blank"
    assert clean_tags([" Hot Lead "]) == ["hot lead"], "inner spaces must stay"
    assert clean_tags([]) == []


def test_score_map() -> None:
    assert score_map([("doc-1", 0.9), ("doc-2", 0.0), ("doc-3", -1.0)]) == {"doc-1": 0.9}
    assert score_map([]) == {}


def test_add_tag() -> None:
    assert add_tag("vip") == ["vip"]
    assert add_tag("new") == ["new"], "calls must not share the default list"
    original = ["new"]
    assert add_tag("vip", original) == ["new", "vip"]
    assert original == ["new"], "the input list must not be modified"
    empty: list[str] = []
    assert add_tag("vip", empty) == ["vip"]
    assert empty == [], "the input list must not be modified, even when it is empty"


def test_top_ids() -> None:
    results = [("a", 0.2), ("b", 0.9), ("c", 0.5), ("d", 0.7)]
    assert top_ids(results, limit=2) == ["b", "d"]
    assert top_ids(results) == ["b", "d", "c"]
    assert top_ids(results, limit=10) == ["b", "d", "c", "a"]
    assert top_ids(results, limit=0) == []
    assert results[0] == ("a", 0.2), "the input list must not be reordered"


def test_build_id() -> None:
    assert build_id("vs", "", "1") == "vs-1"
    assert build_id("vs", "1", separator="_") == "vs_1"
    assert build_id() == ""


def test_drop_none() -> None:
    assert drop_none(name="An", age=None, score=0) == {"name": "An", "score": 0}
    assert drop_none(text="", active=False) == {"text": "", "active": False}
    assert drop_none() == {}
