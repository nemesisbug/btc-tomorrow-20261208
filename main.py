"""BTC tomorrow call: writes the call to /output/entry.txt."""
import os

ENTRY = (
    "BTC rises to $49,800 tomorrow: short covering after the $40,800 "
    "capitulation low meets ETF outflows slowing from last week's $1.8 "
    "billion pace into the FOMC decision. Invalidation: a four-hour close below "
    "$46,200."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
