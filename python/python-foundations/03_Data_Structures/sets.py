"""
Sets: Unordered Unique Elements & Set Operations
"""

if __name__ == "__main__":
    batch_1 = {101, 102, 103, 103}
    batch_2 = {102, 103, 104, 105}

    print("Unique batch_1:", batch_1)
    print("Union:", batch_1 | batch_2)
    print("Intersection:", batch_1 & batch_2)
    print("Only in batch_1:", batch_1 - batch_2)
    print("Symmetric diff:", batch_1 ^ batch_2)
