"""Your Wallet's One-Line Yelp Review of Your Spending.

Goal: one English Yelp-style line (<=199 chars incl. newline) in which
a tired wallet rates its owner's spending. Scored on star-rating
energy plus a specific impulse buy or forgotten subscription, the
wallet's put-upon-but-fond first-person voice, concrete amounts, and
a fresh angle instead of a stock empty-wallet line.
"""

import os

LIMIT = 199

CANDIDATES = [
    "★☆☆☆☆ My owner spends too much money and I am always empty, please help.",
    "★★☆☆☆ Lovely owner, terrible tenant: $14.99 a month for a meditation app since March, then panic-bought $38 socks at 2:13 a.m. to feel calm.",
    "★☆☆☆☆ He pays for three streaming services, watches one, and calls the other two 'emotional support subscriptions'.",
    "★★★☆☆ Five stars for generosity, minus two for the $89 'emergency' game skin bought during a work meeting he was presenting in.",
    "★★☆☆☆ She saves every receipt for budgeting, then buys a $42 candle called 'Financial Peace' to celebrate the spreadsheet.",
]

# Specific purchases / amounts / habits only a wallet would know.
SPECIFIC = ["$14.99", "meditation app", "since march", "2:13 a.m.", "socks",
            "three streaming", "$89", "game skin", "$42 candle", "spreadsheet"]
STARS = ["★☆☆☆☆", "★★☆☆☆", "★★★☆☆"]
TWIST = ["feel calm", "emotional support subscriptions", "presenting in", "the spreadsheet"]
BAD = ["always empty", "please help", "too much money"]


def score(text):
    low = text.lower()
    points = 0
    points += 3 * sum(w in low for w in SPECIFIC)
    points += 5 * sum(w in text for w in STARS)
    points += 8 * sum(low.rstrip(".").endswith(w) or low.rstrip("'.").endswith(w) for w in TWIST)
    points -= 12 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    points -= abs(len(text) - 135) // 25
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: exactly one line"
    assert best.startswith("★") and "$" in best, "gate: stars plus a specific amount"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
