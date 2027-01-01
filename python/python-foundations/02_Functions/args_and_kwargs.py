"""
*args (variable positional) and **kwargs (variable keyword)
"""


def log_batch(batch_name: str, *metrics: float, **tags: str) -> dict:
    return {
        "batch": batch_name,
        "count": len(metrics),
        "sum": round(sum(metrics), 2),
        "tags": tags,
    }


if __name__ == "__main__":
    result = log_batch("daily_sales", 10.5, 20.0, 35.25, source="sql_server", layer="silver")
    print(result)
