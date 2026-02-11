"""Properly formatted, lint-clean, but has type errors."""


def greet(name: str) -> str:
    """Return a greeting for *name*."""
    return f"Hello, {name}!"


def bad_assignment() -> None:
    """Demonstrate a type error."""
    x: str = 42  # type error: int cannot be assigned to str
    print(x)
