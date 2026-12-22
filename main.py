# SPDX-License-Identifier: MIT
import os

# Golden Fourteen Decigram: 14g, 2.5g fragrance + 11.5g alcohol.
# Vanilla heaviest 0.4g, bergamot smallest 0.1g. Checkpoints 0.8/1.8/2.5.
RECIPE = (
    "Golden Fourteen Decigram, a J'adore-inspired perfume for "
    "one 14g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 11.5g perfumer's "
    "alcohol, base first: vanilla 0.4g, musk 0.2g, cedar 0.1g, "
    "blackberry 0.1g; scale checkpoint 0.8g, reweigh if it "
    "misses. Heart next: jasmine 0.2g, rose 0.2g, "
    "lily-of-the-valley 0.1g, tuberose 0.1g, freesia 0.1g, plum "
    "0.1g, orchid 0.1g, violet 0.1g; checkpoint 1.8g. Top last: "
    "pear 0.2g, magnolia 0.1g, melon 0.1g, peach 0.1g, mandarin "
    "0.1g, bergamot 0.1g, smallest because it shouts; checkpoint "
    "2.5g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
