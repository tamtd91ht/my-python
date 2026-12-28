"""Exercise 0 is solved as a model. Replace each `raise NotImplementedError` with your own code."""


def long_words(words: list[str], min_length: int) -> list[str]:
    """Exercise 0 (solved): keep words with at least min_length characters, in upper case.

    long_words(["an", "binh"], 3) -> ["BINH"]
    """
    # The same thing with a loop:
    #     result = []
    #     for word in words:
    #         if len(word) >= min_length:
    #             result.append(word.upper())
    #     return result
    return [word.upper() for word in words if len(word) >= min_length]


def clean_tags(tags: list[str]) -> list[str]:
    """Exercise 1: strip and lower-case every tag, dropping the blank ones.

    clean_tags([" VIP ", "", "New"]) -> ["vip", "new"]
    """
    return [tag.lower().strip() for tag in tags if tag.strip()]


def score_map(results: list[tuple[str, float]]) -> dict[str, float]:
    """Exercise 2: turn (doc_id, score) pairs into a dict, dropping scores that are 0 or less.

    score_map([("doc-1", 0.9), ("doc-2", 0.0)]) -> {"doc-1": 0.9}
    """
    return {key:value for key, value in results if value > 0}

def add_tag(tag: str, tags: list[str] | None = None) -> list[str]:
    """Exercise 3: return a NEW list with tag at the end; the list passed in must not change.

    add_tag("vip") -> ["vip"]
    add_tag("vip", ["new"]) -> ["new", "vip"]
    """
    if tags is None:
        tags = []
    return [*tags, tag]


def top_ids(results: list[tuple[str, float]], *, limit: int = 3) -> list[str]:
    """Exercise 4: return the ids of the `limit` highest scores, best first. See notes section 5 for sorted().

    top_ids([("a", 0.2), ("b", 0.9), ("c", 0.5)], limit=2) -> ["b", "c"]
    """
    ordered = sorted(results, key=lambda result: result[1], reverse=True)
    return [doc_id for doc_id, _ in ordered[:limit]]

def build_id(*parts: str, separator: str = "-") -> str:
    """Exercise 5: join the parts that are not empty.

    build_id("vs", "", "1") -> "vs-1"
    build_id("vs", "1", separator="_") -> "vs_1"
    """
    new_list = [s for s in parts if s != ""]
    return separator.join(new_list)


def drop_none(**fields: object) -> dict[str, object]:
    """Exercise 6: return the fields whose value is not None. Keep 0, "" and False.

    drop_none(name="An", age=None, score=0) -> {"name": "An", "score": 0}
    """
    return {key:value for key, value in fields.items() if value is not None}
    #results: dict[str, object] = {}
    #for key, value in fields.items():
    #    if value is None:
    #        continue
    #    results[key] = value
    #return results
