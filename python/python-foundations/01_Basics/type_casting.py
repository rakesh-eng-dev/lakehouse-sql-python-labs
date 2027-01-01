"""
Type Casting (Explicit & Implicit Conversion)
---------------------------------------------
CSV and JSON sources often land as strings; casting early prevents silent bugs.
"""

if __name__ == "__main__":
    # Implicit casting (int + float -> float)
    qty = 3
    price = 19.5
    line_total = qty * price
    print(f"Implicit: {line_total} ({type(line_total).__name__})")

    # Explicit casting
    raw_id = "105"
    raw_amount = "249.75"
    raw_flag = 1

    print("int:", int(raw_id))
    print("float:", float(raw_amount))
    print("str:", str(105))
    print("bool:", bool(raw_flag), bool(0), bool(""), bool("data"))

    # Safe casting helper (similar to SQL TRY_CAST)
    def try_cast_float(val: str, default: float = 0.0) -> float:
        try:
            return float(val.strip())
        except (ValueError, AttributeError):
            return default

    for sample in ["45.9", " 10 ", "N/A", ""]:
        print(f"try_cast_float({sample!r}) -> {try_cast_float(sample)}")
