"""Write the router's alibi to /output/entry.txt."""

import os

LINE = (
    "Sorry \u2014 right as you said \u201cyou're hired,\u201d I realized your laptop "
    "had been cheating on me with the caf\u00e9 WiFi, so I walked out."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
