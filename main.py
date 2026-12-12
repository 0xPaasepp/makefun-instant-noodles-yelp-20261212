"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

make.fun entry: writes one Yelp-style line, spoken by a single pack
of instant noodles, to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output). Pure standard library, deterministic.
"""

import os

REVIEW = (
    "1 star: I expired in March and I'm still his most stable "
    "relationship: boiled at 2:13am, eaten from the pot over the "
    "sink, and he'll text his ex 'u up?' before he ever finds me a "
    "clean bowl."
)


def main() -> None:
    # Self-check against the sealed gate: 1-199 chars, one line, not blank.
    assert 1 <= len(REVIEW) <= 199, "review outside the 1-199 char gate"
    assert "\n" not in REVIEW and REVIEW.strip(), "review must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
