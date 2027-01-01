"""
Conditionals: if / elif / else and Ternary Expressions
"""

if __name__ == "__main__":
    score = 750
    if score >= 800:
        tier = "Platinum"
    elif score >= 500:
        tier = "Gold"
    else:
        tier = "Standard"

    status = "Active" if score > 0 else "Inactive"
    print(f"Score={score} -> Tier={tier}, Status={status}")
