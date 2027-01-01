"""Recompute the paired results from the public numeric data. Requires NumPy."""
import csv
from pathlib import Path

import numpy as np


def main():
    with Path(__file__).with_name("scores.csv").open(encoding="utf-8") as source:
        rows = csv.reader(source)
        assert next(rows) == ["units", "dominant_hits", "dominant_unsupported",
                              "simultaneous_hits", "simultaneous_unsupported"]
        data = np.array(list(rows), dtype=int)
    assert data.shape == (118, 5) and np.all(data >= 0)
    units, dh, du, sh, su = data.T
    assert units.sum() == 264 and np.all((dh <= units) & (sh <= units))
    for name, hit, extra in [("Dominant", dh, du), ("Simultaneous", sh, su)]:
        print(name)
        print("  Matched, missed, unsupported, net:",
              hit.sum(), (units - hit).sum(), extra.sum(), (hit - extra).sum())
        print("  Matched and net per pair:", round(hit.mean(), 3), round((hit-extra).mean(), 3))
        print("  Complete with no unsupported claim:", sum((hit == units) & (extra == 0)))
        print("  Pairs with 0 through 5 matches:", np.bincount(hit, minlength=6).tolist())
        for n in (2, 3):
            print(f"  At least {n} matches:", sum(hit >= n), "of", sum(units >= n),
                  "eligible and", sum((hit >= n) & (extra == 0)), "without extras")
        for group in (units == 1, units > 1):
            print(f"  {group.sum()} pairs, matched and unsupported:",
                  hit[group].sum(), extra[group].sum())

    for cost in (0, 1, 2):
        first, second = dh - cost * du, sh - cost * su
        diff = second - first
        print(f"Penalty {cost} | totals D / S: {first.sum()} / {second.sum()} "
              f"| S minus D: {diff.sum():+} | D wins / ties / S wins: "
              f"{sum(diff < 0)} / {sum(diff == 0)} / {sum(diff > 0)}")
        if cost == 1:
            # Resample the paired difference, preserving within-pair dependence.
            rng = np.random.default_rng(5009)
            samples = rng.choice(diff, size=(50000, len(diff)), replace=True)
            low, high = np.percentile(samples.mean(axis=1), [2.5, 97.5])
            print(f"  Mean difference {diff.mean():+.3f}. "
                  f"Descriptive 95% percentile interval [{low:+.3f}, {high:+.3f}].")


if __name__ == "__main__":
    main()
