"""Minimum Currency Principle | World Cup proposal by Daniel Wanderley Pragana.
Python 3.9+. Run without arguments to use the bundled monthly extract.
Run with --csv PATH to check against a full InforEuro CSV, or --online to
rebuild the rankings from the European Commission API without overwriting data.
"""
import argparse
import csv
import json
import time
import urllib.request
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MONTHS = [f"{y}-{m:02d}" for y in range(2010, 2027) for m in range(1, 13)]
NAMES = {"STD": "São Tomé and Príncipe", "IRR": "Iran", "VEN": "Venezuela",
         "VND": "Vietnam", "LBP": "Lebanon"}
COLUMNS = ["month", "currencies", "first", "units_per_eur_1", "second",
           "units_per_eur_2", "ves_units_per_eur_from_oct_2021"]


def issuer(code):
    return {"VEF": "VEN", "VES": "VEN", "STN": "STD", "BYN": "BYR",
            "SLE": "SLL", "ZWG": "ZWL"}.get(code, code)


def clean(month, fx):
    """Keep the unit current on the first of the month, as in the initial MCP study."""
    rates = fx.copy()
    for start, old, new, factor in [
        ("2016-07", "BYR", "BYN", 10000), ("2018-01", "STD", "STN", 1000),
        ("2018-09", "VEF", "VES", None), ("2022-07", "SLL", "SLE", None),
        ("2024-05", "ZWL", "ZWG", None)
    ]:
        if month == start and factor and new not in rates:
            rates[new] = rates[old] / factor
        rates.pop(old if month >= start else new, None)
    if month == "2021-10":
        rates["VES"] /= 1000000
    return rates


def download():
    for month in MONTHS:
        url = ("https://ec.europa.eu/budg/inforeuro/api/public/monthly-rates"
               f"?year={month[:4]}&month={int(month[-2:])}")
        with urllib.request.urlopen(url, timeout=50) as f:
            rows = json.load(f, parse_float=D)
        for r in rows:
            if (r["value"] or 0) > 0:
                yield month, r["isoA3Code"], r["value"]
        time.sleep(.3)


def extract(rows):
    raw = {t: {} for t in MONTHS}
    for t, code, val in rows:
        if t in raw and D(val) > 0:
            assert code not in raw[t], (t, code)
            raw[t][code] = D(val)
    data = []
    for t in MONTHS:
        d = clean(t, raw[t])
        assert len(d) > 100, t
        ranks = sorted(d, key=lambda c: (-d[c], c))
        a, b = ranks[:2]
        assert issuer(a) != issuer(b) and d[a] > d[b] > d[ranks[2]], t
        data.append((t, len(d), a, d[a], b, d[b], d["VES"] if t >= "2021-10" else None))
    return data


def load():
    with (ROOT / "monthly.csv").open(encoding="utf-8", newline="") as f:
        rows = csv.reader(f)
        assert next(rows) == COLUMNS
        data = [(t, int(n), a, D(x), b, D(y), D(z) if z else None)
                for t, n, a, x, b, y, z in rows]
    assert [r[0] for r in data] == MONTHS
    assert all(x > y > 0 and issuer(a) != issuer(b) for _, _, a, x, b, y, _ in data)
    return data


def run(data, rotate=True, old_scale=False):
    """The host is chosen once. Matches use the unrestricted monthly minimum."""
    months = []
    previous = None
    for t, _, a, x, b, y, ves in data:
        if t < "2010-06":
            continue
        rates = {a: x, b: y}
        if old_scale and ves is not None:
            rates["VES"] = ves * 1000000
        ranked = sorted(rates, key=lambda c: (-rates[c], c))
        low = issuer(ranked[0])
        if len(months) % 48 == 0:
            start = t
            code = next(c for c in ranked if not rotate or issuer(c) != previous)
            host = issuer(code)
            previous = host
        months.append((t, start, int(start[:4]) + 4, code, host, low, int(host == low)))
    return months


def describe(seq):
    counts = Counter(seq)
    switches = sum(a != b for a, b in zip(seq, seq[1:]))
    return dict(changes=switches, issuers=len(counts), months=dict(counts))


def report(data):
    rows = run(data)
    n = len(rows) // 48 * 48
    print("All 204 baseline months", describe([issuer(r[2]) for r in data]))
    print("Complete cycles only", n)
    print("Monthly", describe([r[5] for r in rows[:n]]))
    print("Four-year", describe([r[4] for r in rows[:n]]))
    hits = sum(r[6] for r in rows[:n])
    print(f"Matches {hits}/{n} = {100*hits/n:.2f}%")
    for i in range(0, len(rows), 48):
        group = rows[i:i+48]
        t, _, cup, code, host, _, _ = group[0]
        print(t, cup, NAMES[host], code, sum(r[6] for r in group), "/", len(group))
    print("Hosts without the consecutive-host exclusion",
          [r[4] for r in run(data, rotate=False)[::48]])
    print("Hosts retaining the pre-October 2021 bolívar scale",
          [r[4] for r in run(data, old_scale=True)[::48]])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    g = parser.add_mutually_exclusive_group()
    g.add_argument("--csv", type=Path, help="Full positive quotes: month,code,units_per_eur")
    g.add_argument("--online", action="store_true", help="Rebuild from InforEuro")
    args = parser.parse_args()
    data = load()
    if args.csv or args.online:
        if args.csv:
            with args.csv.open(encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                next(reader)
                rebuilt = extract(reader)
        else:
            rebuilt = extract(download())
        changes = [a[0] for a, b in zip(data, rebuilt) if a != b]
        print("Months differing from the snapshot:", changes)
        data = rebuilt
    rows = report(data)
    if not (args.csv or args.online):
        assert [r[4] for r in rows[::48]] == ["STD", "IRR", "VEN", "IRR", "LBP"]
        assert [sum(r[6] for r in rows[i:i+48]) for i in range(0, len(rows), 48)] == [2,46,24,27,0]
        assert [describe([r[k] for r in rows[:192]])["changes"] for k in (5, 4)] == [8,3]
        assert (len(rows), len(rows[192:])) == (199, 7)


if __name__ == "__main__":
    main()
