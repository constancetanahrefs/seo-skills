#!/usr/bin/env python3
"""
Mark a keyword as selected in keyword-ideas.csv.

Usage:
    python3 mark_keyword_selected.py "keyword phrase"

Exit codes:
    0 - success
    1 - keyword not found
    2 - file not found
    3 - invalid usage (wrong number of arguments)
"""

import sys
import csv
import os
from pathlib import Path


def main():
    if len(sys.argv) != 2:
        print("Usage: mark_keyword_selected.py \"keyword phrase\"", file=sys.stderr)
        sys.exit(3)

    target_keyword = sys.argv[1].strip().lower()

    # Look for keyword-ideas.csv in cwd or parent directories
    csv_path = None
    for search_dir in [Path.cwd(), Path.cwd().parent]:
        candidate = search_dir / "keyword-ideas.csv"
        if candidate.exists():
            csv_path = candidate
            break

    if csv_path is None:
        print("Error: keyword-ideas.csv not found in current or parent directory", file=sys.stderr)
        sys.exit(2)

    rows = []
    found = False
    fieldnames = None

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = list(reader.fieldnames or [])
        if "selected" not in fieldnames:
            fieldnames.append("selected")
        for row in reader:
            if row.get("keyword", "").strip().lower() == target_keyword:
                row["selected"] = "yes"
                found = True
            rows.append(row)

    if not found:
        print(f"Error: keyword '{target_keyword}' not found in {csv_path}", file=sys.stderr)
        sys.exit(1)

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Marked '{target_keyword}' as selected in {csv_path}")


if __name__ == "__main__":
    main()
