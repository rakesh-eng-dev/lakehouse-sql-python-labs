"""
Lists: Ordered, Mutable Collections
"""

if __name__ == "__main__":
    products = ["Bottle", "Tire", "Socks"]
    products.append("Caps")
    products.insert(1, "Gloves")
    print("List:", products)
    print("Slice [1:3]:", products[1:3])
    removed = products.pop()
    print(f"Popped: {removed} | Remaining: {products}")
