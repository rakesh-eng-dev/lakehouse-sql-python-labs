"""
Dictionaries: Key-Value Lookups (Mirroring JSON Records)
"""

if __name__ == "__main__":
    customer = {"id": 1, "first_name": "Jossef", "country": "Germany", "score": 350}
    print("Country:", customer["country"])
    print("Email (safe):", customer.get("email", "N/A"))

    customer["score"] = 400
    for key, value in customer.items():
        print(f"  {key}: {value}")
