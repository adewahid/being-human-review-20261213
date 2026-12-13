"""One-line product review of being human.

The joke is built like a real customer review: praise the product's
best features first (snacks, sunsets), then complain about the
maintenance costs nobody warned me about, and let the star rating
deliver the verdict.
"""

import os

# Revised line: cut the "because if you" padding so the warranty
# punchline arrives sooner, swapped "embarrassing moments" for the
# more specific "2014" (everyone has that one year), and added the
# teeth-insurance complaint as a third maintenance failure — three
# specific gripes in a row read faster and funnier than two.
REVIEW = (
    "Great snacks and sunsets, awful maintenance: sleep wrong and "
    "the warranty voids, teeth need separate insurance, brain "
    "replays 2014 nightly: ★★☆☆☆"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW)


if __name__ == "__main__":
    main()
