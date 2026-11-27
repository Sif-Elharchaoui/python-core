"""Show how Python names refer to objects: aliasing, rebinding, function arguments."""

# Use == to compare values. In normal code, use is for None checks.
# The identity checks below are intentional demonstrations of object identity.


def append_item(items: list[str], item: str) -> None:
    """Append item to items in place."""
    items.append(item)


def with_item(items: list[str], item: str) -> list[str]:
    """Return a new list without changing the original."""
    return items + [item]


def demo_aliasing() -> None:
    """Prove that two names can share one list."""
    names = ["Ali", "Sara"]
    other_names = names

    other_names.append("Adam")

    assert names == ["Ali", "Sara", "Adam"]
    assert other_names == ["Ali", "Sara", "Adam"]
    assert names is other_names


def demo_rebinding() -> None:
    """Prove that rebinding changes which object a name refers to."""
    names = ["Ali", "Sara"]
    other_names = names

    other_names = ["Adam", "John"]

    assert names == ["Ali", "Sara"]
    assert other_names == ["Adam", "John"]
    assert names is not other_names

    # Integers are immutable.
    x = 5
    y = x

    assert x is y

    y += 1

    assert x == 5
    assert y == 6
    assert x is not y


def demo_functions() -> None:
    """Prove that functions can mutate or return a new list."""
    names = ["Ali", "Sara"]

    append_item(names, "Adam")

    assert names == ["Ali", "Sara", "Adam"]

    new_names = with_item(names, "John")

    assert new_names == ["Ali", "Sara", "Adam", "John"]
    assert names == ["Ali", "Sara", "Adam"]
    assert new_names is not names


def main() -> None:
    """Run all demonstrations."""
    demo_aliasing()
    demo_rebinding()
    demo_functions()

    print("All demos passed.")


if __name__ == "__main__":
    main()
