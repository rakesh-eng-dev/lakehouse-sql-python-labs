"""
Operators in Python
-------------------
Covers arithmetic, comparison, logical, assignment, membership, and identity.
"""

if __name__ == "__main__":
    # 1. Arithmetic
    a, b = 17, 5
    print("Add:", a + b, "Sub:", a - b, "Mul:", a * b)
    print("Div:", a / b, "Floor Div:", a // b, "Mod:", a % b, "Power:", a ** 2)

    # 2. Comparison
    print("Equal:", a == b, "Not equal:", a != b, "Greater:", a > b)

    # 3. Logical
    is_valid, has_id = True, False
    print("AND:", is_valid and has_id, "OR:", is_valid or has_id, "NOT:", not has_id)

    # 4. Assignment shortcuts
    total = 100
    total += 25  # same as total = total + 25
    total -= 10
    print("Running total:", total)

    # 5. Membership (in / not in)
    allowed_layers = {"bronze", "silver", "gold"}
    print("'silver' allowed?", "silver" in allowed_layers)
    print("'raw' missing?", "raw" not in allowed_layers)

    # 6. Identity (is / is not) — always use 'is None' for null checks
    score = None
    print("score is None:", score is None)
