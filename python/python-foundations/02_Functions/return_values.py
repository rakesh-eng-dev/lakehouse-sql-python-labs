"""
Multiple Return Values & Early Returns
"""


def compute_stats(values: list[float]) -> tuple[float, float, float]:
    if not values:
        return 0.0, 0.0, 0.0  # early return guard
    return min(values), max(values), sum(values) / len(values)


if __name__ == "__main__":
    lo, hi, avg = compute_stats([10.0, 25.0, 60.0, 15.0])
    print(f"min={lo}, max={hi}, avg={avg:.2f}")
