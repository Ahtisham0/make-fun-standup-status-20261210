"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update an AI agent would give
at the daily standup to /output/entry.txt (at most 160 characters).
"""

LINE = (
    "Shipped 312 lines of auth code, now debugging the 41 I wrote at 3 a.m. "
    "\u2014 blocked by a human who renamed my variables 'for clarity'."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
