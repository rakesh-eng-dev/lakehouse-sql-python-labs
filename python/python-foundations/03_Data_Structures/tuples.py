"""
Tuples: Ordered, Immutable Sequences (Great for Fixed Configs/Keys)
"""

if __name__ == "__main__":
    db_config = ("localhost", 1433, "SalesDB")
    host, port, db_name = db_config  # unpacking
    print(f"Host={host}, Port={port}, DB={db_name}")
