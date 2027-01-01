"""
Variable Scope (LEGB Rule)
--------------------------
L = Local, E = Enclosing, G = Global, B = Built-in
"""

GLOBAL_ENV = "dev"  # Global scope


def outer_pipeline(batch_id: int) -> None:
    prefix = f"batch_{batch_id}"  # Enclosing scope

    def format_table(name: str) -> str:
        local_suffix = "clean"  # Local scope
        return f"{GLOBAL_ENV}.{prefix}_{name}_{local_suffix}"

    print(format_table("orders"))


def demonstrate_shadowing() -> None:
    GLOBAL_ENV = "staging"  # Shadows global locally; does NOT modify module variable
    print("Inside function:", GLOBAL_ENV)


if __name__ == "__main__":
    outer_pipeline(42)
    demonstrate_shadowing()
    print("Outside function:", GLOBAL_ENV)
