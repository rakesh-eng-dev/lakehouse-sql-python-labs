"""
Input Handling & Safe CLI Parsing
---------------------------------
In real pipelines, raw input comes from files, APIs, env vars, or CLI flags.
Always strip whitespace and validate conversions before use.
"""


def parse_positive_int(raw_value: str) -> int:
    """Safely parse a string into a positive integer."""
    cleaned = raw_value.strip()
    if not cleaned.isdigit():
        raise ValueError(f"Expected positive integer, got: {raw_value!r}")
    value = int(cleaned)
    if value <= 0:
        raise ValueError(f"Value must be > 0, got: {value}")
    return value


if __name__ == "__main__":
    # Simulated raw inputs (swap with input(...) if running interactively)
    samples = ["  101 ", "250", "-5", "abc"]
    for s in samples:
        try:
            print(f"Raw {s!r:8} -> Parsed: {parse_positive_int(s)}")
        except ValueError as err:
            print(f"Raw {s!r:8} -> Rejected: {err}")
