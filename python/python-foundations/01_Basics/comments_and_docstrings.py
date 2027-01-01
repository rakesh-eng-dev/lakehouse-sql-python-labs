"""
Comments and Docstrings in Python
---------------------------------
Why they matter in Data Engineering:
- Comments explain *why* a transformation or edge-case fix exists.
- Docstrings document function/class contracts for teammates and linters.
"""

# 1. Single-line comment: short inline clarification
tax_rate = 0.18  # GST rate applied to domestic invoices

# 2. Multi-line block comment (using stacked '#' lines - PEP 8 preferred)
# Clean incoming customer records before loading into Silver layer.
# Null scores are replaced with 0 to avoid downstream aggregation errors.


# 3. Module/Function/Class Docstrings (triple double-quotes)
def normalize_country(raw_country: str) -> str:
    """Normalize a raw country string for consistent dimension joins.

    Args:
        raw_country: Uncleaned country text from source CSV/API.

    Returns:
        Stripped uppercase country name (e.g., 'USA', 'GERMANY').
    """
    return raw_country.strip().upper()


if __name__ == "__main__":
    print(normalize_country("  germany "))
    print("\n--- Docstring via __doc__ ---")
    print(normalize_country.__doc__)
