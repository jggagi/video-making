#!/usr/bin/env python3
"""Compare user-supplied local JSON/CSV metrics at like observation ages."""

import argparse
from collections import defaultdict
import csv
import json
import math
from pathlib import Path
import sys

EVENTS = ("completed", "saves", "retained_3s", "likes", "comments", "shares", "follows")
COUNTS = ("plays", "impressions", "cover_clicks", *EVENTS)


def read_rows(path):
    if not path.is_file() or path.suffix.lower() not in (".csv", ".json"):
        raise ValueError("expected a local CSV or JSON file")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        if path.suffix.lower() == ".json":
            return json.load(stream)
        reader = csv.DictReader(stream, strict=True)
        if not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames):
            raise ValueError("missing or duplicate CSV header")
        rows = []
        for row in reader:
            if None in row:
                raise ValueError(f"extra CSV column on line {reader.line_num}")
            item = {key: value.strip() for key, value in row.items() if value and value.strip()}
            for key in (*COUNTS, "hours", "avg_watch_seconds"):
                if key in item:
                    item[key] = (float if key in ("hours", "avg_watch_seconds") else int)(item[key])
            rows.append(item)
        return rows


def check_row(row):
    if not isinstance(row, dict):
        raise ValueError("expected a record")
    for key in ("id", "variant"):
        if not isinstance(row.get(key), str) or not row[key].strip():
            raise ValueError(f"missing {key}")
    age = row.get("hours")
    if type(age) not in (int, float) or not math.isfinite(age) or age <= 0:
        raise ValueError("invalid observation age")
    for key in COUNTS:
        value = row.get(key)
        if key != "plays" and value is None:
            continue
        if type(value) is not int or value < 0:
            raise ValueError(f"expected a nonnegative count for {key}")
    if any((row.get(key) or 0) > row["plays"] for key in ("completed", "retained_3s")):
        raise ValueError("retained or completed exceeds plays")
    clicks, impressions = row.get("cover_clicks"), row.get("impressions")
    if clicks is not None and (impressions is None or clicks > impressions):
        raise ValueError("check cover_clicks and impressions")
    avg = row.get("avg_watch_seconds")
    if avg is not None and (type(avg) not in (int, float) or not math.isfinite(avg) or avg < 0):
        raise ValueError("invalid avg_watch_seconds")


def summarize(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("empty dataset")
    groups = defaultdict(list)
    seen = set()
    for row in rows:
        check_row(row)
        age = row["hours"]
        key = (row["id"].strip(), age)
        if key in seen:
            raise ValueError("duplicate observation for this work and age")
        seen.add(key)
        groups[age, row["variant"].strip()].append(row)

    out = []
    for (age, variant), group in sorted(groups.items()):
        item = dict(hours=age, variant=variant, posts=len(group), plays=sum(r["plays"] for r in group))
        for key in (*EVENTS, "avg_watch_seconds", "cover_clicks"):
            base = "impressions" if key == "cover_clicks" else "plays"
            subset = [r for r in group if r.get(key) is not None and r[base] > 0]
            denom = sum(r[base] for r in subset)
            total = sum(r[key] * r[base] if key == "avg_watch_seconds" else r[key] for r in subset)
            item[key] = {"posts": len(subset), base: denom,
                         ("per_impression" if key == "cover_clicks" else "per_play"): total / denom if denom else None}
        out.append(item)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(summarize(read_rows(args.file)), ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, OSError, OverflowError, csv.Error) as error:
        print(f"Invalid metrics: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
