"""Recount the paired public observations with Python 3.10+."""
import csv
from collections import Counter
from pathlib import Path

DATA = Path(__file__).with_name("observations.csv")


def compare(rows):
    seen, counts = set(), Counter()
    for row in rows:
        if len(row) != 4:
            raise ValueError("Expected four fields")
        source, key, before, after = row
        if source not in ("GovCERT.HK", "HKCERT") or not key.isdecimal():
            raise ValueError("Invalid source or record")
        if (source, key) in seen:
            raise ValueError("Duplicate observation")
        seen.add((source, key))
        if before not in ("0", "1") or after not in ("0", "1"):
            raise ValueError("Missing or invalid observation")
        counts[(before, after)] += 1
    if not seen:
        raise ValueError("Empty sample")
    kept = counts["1", "1"]
    return dict(total=len(seen), before=kept + counts["1", "0"],
                after=kept + counts["0", "1"], added=counts["0", "1"],
                lost=counts["1", "0"], pending=counts["0", "0"] + counts["1", "0"])


def load():
    with DATA.open(encoding="utf-8", newline="") as stream:
        rows = csv.reader(stream)
        if next(rows, []) != ["source", "record", "v1.3.1", "v1.3.2"]:
            raise ValueError("Unexpected header")
        return list(rows)


if __name__ == "__main__":
    data = load()
    for name in ("HKCERT", "GovCERT.HK", "Total"):
        result = compare(r for r in data if name == "Total" or r[0] == name)
        print(name, result)
        for label in ("before", "after"):
            print(f"  {label}: {result[label] / result['total']:.1%}")
