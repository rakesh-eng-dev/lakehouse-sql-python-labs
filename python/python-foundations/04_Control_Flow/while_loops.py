"""
While Loops: Retry / Polling Pattern
"""

if __name__ == "__main__":
    attempts = 0
    max_attempts = 3
    while attempts < max_attempts:
        attempts += 1
        print(f"Retry {attempts}/{max_attempts}...")
