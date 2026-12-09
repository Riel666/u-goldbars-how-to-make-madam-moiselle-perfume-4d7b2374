"""Write one short DIY recipe, at most 280 characters, for making Madam Moiselle perfume at home from the public notes, to /output/entry.txt.

Ingredients and proportions first, then maceration steps and a safety note."""

import os

LINE = "In 30 ml perfumer's alcohol mix 8 drops orange, 6 bergamot, 4 mandarin, 3 orange blossom; add 4 rose, 3 jasmine, 2 ylang ylang, 1 mimosa; then 3 patchouli, 2 vetiver, 2 tonka, 1 vanilla, 1 opoponax. Macerate 4 weeks, shake weekly, filter, and patch-test on skin before wearing."

MAX_CHARS = 280


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
