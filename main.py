"""One-sentence backup plan for a total Wi-Fi outage.

The joke: when the network collapses, the houseplant gets promoted
to head of IT, clipboard and all, and promptly fires the human for
asking the one question every support desk dreads hearing.
"""

import os

LINE = "When the Wi-Fi dies completely, I promote the houseplant to IT, hand it the router and a tiny clipboard, and accept being fired by a fern for asking if it's plugged in."
OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    write_entry()
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
