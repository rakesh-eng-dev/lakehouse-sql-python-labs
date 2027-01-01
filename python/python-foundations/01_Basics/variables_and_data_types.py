"""
Variables and Core Data Types
-----------------------------
Demonstrates Python primitive types, type hints, and f-string formatting.
"""

if __name__ == "__main__":
    order_id: int = 1001
    unit_price: float = 29.99
    product_name: str = "Stainless Bottle"
    is_shipped: bool = True
    discount: None = None

    print(f"order_id={order_id} ({type(order_id).__name__})")
    print(f"unit_price={unit_price} ({type(unit_price).__name__})")
    print(f"product_name={product_name!r} ({type(product_name).__name__})")
    print(f"is_shipped={is_shipped} ({type(is_shipped).__name__})")
    print(f"discount={discount} ({type(discount).__name__})")

    # Multiple assignment & unpacking
    layer, table = "silver", "orders_clean"
    print(f"Target: {layer}.{table}")
