"""Your Wallet's One-Line Yelp Review of Your Spending.

Entry for make.fun competition
u-azazex-your-wallet-s-one-line-yelp-review-of-your-0f471abd.

A tired wallet writes a one-line Yelp-style review of the person who
keeps spending its money, and the program writes that line to
/output/entry.txt.
"""

import os

ENTRY_TEXT = (
    "★☆☆☆☆ One star. He bought a $400 espresso machine at 2 a.m., "
    "used it twice, and still pays $14.99 a month for a language app "
    "untouched since spring. I am exhausted \u2014 and weirdly fond of him."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    text = ENTRY_TEXT.strip()
    # Gate contract: 1-199 UTF-8 characters, not only whitespace, one line.
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
