"""
For Loops with range(), enumerate(), and zip()
"""

if __name__ == "__main__":
    names = ["Bottle", "Tire", "Socks"]
    prices = [10, 15, 20]

    for idx, name in enumerate(names, start=1):
        print(f"{idx}. {name}")

    for name, price in zip(names, prices):
        print(f"{name}: ${price}")
