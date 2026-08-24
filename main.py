"""Main application module."""


def greet(name):
    """Greet a person."""
    return f"Hola, {name}!"


def add(a, b):
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    print(greet("Mundo"))
    print(f"2 + 3 = {add(2, 3)}")
