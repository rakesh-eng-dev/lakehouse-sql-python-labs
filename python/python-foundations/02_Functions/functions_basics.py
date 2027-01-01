"""
Functions Basics: Definition, Calling, and Docstrings
"""


def greet_engineer(name: str) -> str:
    """Return a formatted greeting."""
    return f"Welcome to Data Engineering, {name}!"


if __name__ == "__main__":
    print(greet_engineer("Rakesh"))
