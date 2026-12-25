"""Replace each `raise NotImplementedError` with your own code."""


def strip_prefix(id_value: str, prefixes: tuple[str, ...]) -> str:
    """Remove the first prefix that matches; return id_value unchanged if none does.

    strip_prefix("user-abc", ("vs-", "user-")) -> "abc"
    """
   
    for prefix in prefixes:
        if id_value.startswith(prefix):
            return id_value[len(prefix):]
    return id_value


def count_words(text: str) -> dict[str, int]:
    """Count words, ignoring case. Hint: str.lower() and str.split().

    count_words("Hi bot hi") -> {"hi": 2, "bot": 1}
    """
    result: dict[str, int] = {}
    for w in text.lower().split():
        n = result.get(w, 0)
        result[w] = n + 1
    return result


def group_by_user(messages: list[tuple[str, str]]) -> dict[str, list[str]]:
    """Group (user, text) pairs by user, keeping message order.

    group_by_user([("u1", "a"), ("u2", "b"), ("u1", "c")]) -> {"u1": ["a", "c"], "u2": ["b"]}
    """
    result: dict[str, list[str]] = {}
    for tl in messages :
        k = tl[0]
        v = tl[1]
        l = result.get(k, [])
        if v in l:
            pass
        l.append(v)
        result[k] = l
    return result

def last_messages(messages: list[str], n: int) -> list[str]:
    """Return the last n messages (n >= 0). Watch out for n == 0.

    last_messages(["a", "b", "c"], 2) -> ["b", "c"]
    """
    if n < 0:
        return messages
    if n == 0:
        return []
    mlen = len(messages)
    if mlen < n or mlen == n:
        return messages
    return messages[-n:]


def display_name(user: dict[str, str], default: str) -> str:
    """Return user["name"] without surrounding spaces, or default when it is missing or blank.

    display_name({"name": "  An "}, "guest") -> "An"
    """
    for key in user:
        if(key == "name"):
            val = user.get(key, default)
            if val is None:
                return default
            val = val.strip();
            if val == "":
                return default
            return val.strip()
    
    return default

