"""
Nested Records: List of Dictionaries (Tabular Data Pattern)
"""

if __name__ == "__main__":
    orders = [
        {"order_id": 1, "product": "Bottle", "sales": 10},
        {"order_id": 2, "product": "Tire", "sales": 15},
        {"order_id": 3, "product": "Bottle", "sales": 20},
    ]

    totals_by_product: dict[str, int] = {}
    for row in orders:
        prod = row["product"]
        totals_by_product[prod] = totals_by_product.get(prod, 0) + row["sales"]

    print("Totals by product:", totals_by_product)
