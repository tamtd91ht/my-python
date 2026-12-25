"""Run with: python -m step01_basics.examples"""


def collections_demo() -> None:
    scores = {"doc-1": 0.9, "doc-2": 0.4}
    print(scores["doc-1"])
    print(scores.get("missing"))  # None, no exception
    print(scores.get("missing", 0.0))
    for doc_id, score in scores.items():
        print(f"{doc_id} -> {score}")


def slicing_demo() -> None:
    items = ["a", "b", "c", "d"]
    print(items[1:3], items[:2], items[-1], items[-2:])
    print("user-abc123"[len("user-"):])


def equality_demo() -> None:
    a = [1, 2]
    b = [1, 2]
    print(a == b)  # True: same content
    print(a is b)  # False: two different objects


def truthiness_demo() -> None:
    empty: list[str] = []
    if not empty:
        print("empty list is falsy")
    name = ""
    print(name or "anonymous")
    score = 0
    print(score or 1.0)  # 1.0: the trap, a valid 0 was replaced


def main() -> None:
    for demo in (collections_demo, slicing_demo, equality_demo, truthiness_demo):
        print(f"--- {demo.__name__}")
        demo()


if __name__ == "__main__":  # the equivalent of public static void main
    main()
