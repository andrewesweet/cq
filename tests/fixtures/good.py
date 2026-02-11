"""Example well-formatted, lint-clean Python module."""


def greet(name: str) -> str:
    """Return a greeting for *name*."""
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    """Return the sum of *a* and *b*."""
    return a + b


def main() -> None:
    """Run the example."""
    message = greet("world")
    print(message)
    print(add(1, 2))


if __name__ == "__main__":
    main()
