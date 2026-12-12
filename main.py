"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Revised after mock-judging the draft: "cry for help with
seasoning" is a stock gag. The final line stays inside the packet
with that night's exact details -- third packet this week, 2:14
a.m., an essay due at nine -- and turns on the noodles being the
only one present who came with instructions.
"""

import os

ENTRY = (
    "★★☆☆☆ Third packet this week, boiled at 2:14 a.m. over an "
    "essay due at nine — he calls me 'brain food,' yet I'm the only "
    "one here who came with instructions."
)

MIN_CHARS = 1
MAX_CHARS = 199


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
