"""
Loop Control: break, continue, and pass
"""

if __name__ == "__main__":
    amounts = [10, -5, 25, 0, 999, 40]
    cleaned = []

    for amt in amounts:
        if amt <= 0:
            continue  # skip invalid rows
        if amt == 999:
            break     # stop sentinel
        cleaned.append(amt)

    print("Cleaned:", cleaned)
