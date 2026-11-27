#!/usr/bin/env python3
"""Inspect CSV columns, inferred types, and null/empty values."""

import csv
import sys
from collections import Counter


def infer_type(values):
    """Infer int, float, or string from non-empty values."""
    non_empty = [value.strip() for value in values if value.strip()]

    if not non_empty:
        return "string"

    try:
        for value in non_empty:
            int(value)
        return "int"
    except ValueError:
        pass

    try:
        for value in non_empty:
            float(value)
        return "float"
    except ValueError:
        return "string"


def inspect_csv(path):
    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            print("CSV has no column headers.")
            return

        rows = list(reader)
        print(f"Rows: {len(rows)}")
        print(f"Columns: {len(reader.fieldnames)}\n")

        for column in reader.fieldnames:
            values = [row.get(column, "") or "" for row in rows]
            null_count = Counter(not value.strip() for value in values)[True]

            print(f"Column: {column}")
            print(f"  Type: {infer_type(values)}")
            print(f"  Null/empty: {null_count}")
            print(f"  Non-empty: {len(values) - null_count}")


def main():
    if len(sys.argv) != 2:
        print(f"Usage: python {sys.argv[0]} <csv_file>")
        sys.exit(1)

    try:
        inspect_csv(sys.argv[1])
    except (OSError, csv.Error, UnicodeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
