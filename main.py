"""Best One-Line Roast of AI Agents Wins: writes one line to /output/entry.txt."""

import os

# 93 characters, one line.
TEXT = "Your AI agent has read 10,000 docs and still asks you to paste the error message it just saw."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
