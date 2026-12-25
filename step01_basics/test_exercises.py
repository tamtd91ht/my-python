from step01_basics.exercises import count_words, display_name, group_by_user, last_messages, strip_prefix


def test_strip_prefix() -> None:
    prefixes = ("api-key-", "user-", "vs-")
    assert strip_prefix("user-abc", prefixes) == "abc"
    assert strip_prefix("api-key-xyz", prefixes) == "xyz"
    assert strip_prefix("raw", prefixes) == "raw"
    # Only a leading match counts, and only one prefix is removed.
    assert strip_prefix("abc-user-1", prefixes) == "abc-user-1"
    assert strip_prefix("user-vs-1", prefixes) == "vs-1"
    assert strip_prefix("user-user-1", prefixes) == "user-1"


def test_count_words() -> None:
    assert count_words("Hi bot hi") == {"hi": 2, "bot": 1}
    assert count_words("  a   b ") == {"a": 1, "b": 1}
    assert count_words("") == {}


def test_group_by_user() -> None:
    messages = [("u1", "a"), ("u2", "b"), ("u1", "c")]
    assert group_by_user(messages) == {"u1": ["a", "c"], "u2": ["b"]}
    assert group_by_user([]) == {}


def test_last_messages() -> None:
    messages = ["a", "b", "c"]
    assert last_messages(messages, 2) == ["b", "c"]
    assert last_messages(messages, 10) == ["a", "b", "c"]
    assert last_messages(messages, 0) == []
    assert messages == ["a", "b", "c"], "the input list must not be modified"


def test_display_name() -> None:
    assert display_name({"name": "  An "}, "guest") == "An"
    assert display_name({"name": " Van An "}, "guest") == "Van An"
    assert display_name({"name": "   "}, "guest") == "guest"
    assert display_name({}, "guest") == "guest"
