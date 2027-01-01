"""
Parameters & Arguments: Positional, Keyword, and Default Values
"""


def build_table_name(table: str, schema: str = "dbo", env: str = "dev") -> str:
    return f"{env}.{schema}.{table}"


if __name__ == "__main__":
    print(build_table_name("orders"))
    print(build_table_name("orders", "silver"))
    print(build_table_name(table="customers", env="prod", schema="gold"))
