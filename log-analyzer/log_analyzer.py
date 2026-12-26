import sys
from collections import Counter

def analyze(path):
    levels = Counter()
    errors = Counter()
    try:
        with open(path) as file:
            for line in file:
                parts = line.strip().split(" ", 3)
                if len(parts) < 4:
                    continue
                level, message = parts[2], parts[3]
                levels[level] += 1
                if level == "ERROR":
                    errors[message] += 1
    except FileNotFoundError:
        print(f"File not found: {path}")
        return
    print("--- Log Summary ---")
    for level, count in levels.items():
        print(f"{level}: {count}")
    print("--- Top 3 errors ---")
    for message, count in errors.most_common(3):
        print(f"{count}x {message}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 log_analyzer.py <logfile>")
    else:
        analyze(sys.argv[1])
