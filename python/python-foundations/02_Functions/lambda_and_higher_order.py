"""
Lambda Functions with sorted(), map(), and filter()
"""

if __name__ == "__main__":
    orders = [
        {"order_id": 1, "sales": 60},
        {"order_id": 2, "sales": 10},
        {"order_id": 3, "sales": 25},
    ]

    # Sort descending by sales
    ranked = sorted(orders, key=lambda r: r["sales"], reverse=True)
    print("Ranked:", ranked)

    # Filter & transform
    high_value = list(filter(lambda r: r["sales"] >= 20, orders))
    sales_values = list(map(lambda r: r["sales"], high_value))
    print("High-value sales:", sales_values)
