"""Run with: python -m step02_functions.examples"""

from typing import Any


def comprehension_demo() -> None:
    names = ["an", "binh", "chi"]

    upper = []
    for name in names:
        upper.append(name.upper())
    print(upper)
    print([name.upper() for name in names])  # same result in one line

    print([name for name in names if len(name) > 2])
    print({name: len(name) for name in names})


def search(query: str, limit: int = 3, lang: str = "vi") -> str:
    return f"{query}/{limit}/{lang}"


def parameters_demo() -> None:
    print(search("a"))
    print(search("a", 5))
    print(search("a", lang="en"))
    options: dict[str, Any] = {"limit": 5, "lang": "en"}
    print(search("a", **options))  # same as limit=5, lang="en"


def add_wrong(item: str, items: list[str] = []) -> list[str]:  # noqa: B006 - deliberate trap
    items.append(item)
    return items


def mutable_default_demo() -> None:
    print(add_wrong("a"))
    print(add_wrong("b"))  # still holds "a" from the previous call


def show(*args: int, **kwargs: str) -> None:
    print(args, kwargs)


def sorting_demo() -> None:
    pairs = [("doc-1", 0.4), ("doc-2", 0.9)]
    print(sorted(pairs, key=lambda pair: pair[1], reverse=True))
    print(pairs)  # unchanged: sorted() returns a new list


def main() -> None:
    for demo in (comprehension_demo, parameters_demo, mutable_default_demo, sorting_demo):
        print(f"--- {demo.__name__}")
        demo()
    print("--- args and kwargs")
    show(1, 2, lang="vi")


if __name__ == "__main__":
    main()
