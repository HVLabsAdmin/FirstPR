"""A tiny greeting utility — used as a first-PR practice project."""


def greet(name: str) -> str:
    """Return a friendly greeting for the given name.

    If no name is given, returns a generic greeting.
    """
    if not name:
        return "Hello, there!"
    return f"Hello, {name}!"


if __name__ == "__main__":
    import sys

    who = sys.argv[1] if len(sys.argv) > 1 else ""
    print(greet(who))
