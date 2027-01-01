"""
List, Set, and Dict Comprehensions
"""

if __name__ == "__main__":
    raw_sales = [10, 15, -5, 20, 60, 0]

    valid_doubled = [x * 2 for x in raw_sales if x > 0]
    unique_buckets = {"high" if x >= 20 else "low" for x in raw_sales if x > 0}
    index_map = {idx: val for idx, val in enumerate(valid_doubled)}

    print("valid_doubled:", valid_doubled)
    print("unique_buckets:", unique_buckets)
    print("index_map:", index_map)
