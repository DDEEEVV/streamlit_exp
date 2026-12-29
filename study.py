"""Filter a historical monthly dataset, compare regions and export the selected series from Streamlit."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
import csv
from collections import defaultdict


def monthly():
    with (ROOT/'monthly.csv').open() as f:
        return list(csv.DictReader(f))


def analyze():
    groups=defaultdict(list)
    for row in monthly():
        groups[row['region']].append(int(row['cases']))
    return [[k,sum(v),len(v),max(v),sum(v)/len(v)] for k,v in sorted(groups.items())]


if __name__ == "__main__":
    from report import publish
    publish(analyze())
