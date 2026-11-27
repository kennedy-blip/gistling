# CSV Column Null & Type Inspector

A lightweight Python 3 utility that inspects CSV files using only the Python standard library.

## Features

- Counts CSV data rows.
- Lists column names.
- Infers column types: `int`, `float`, or `string`.
- Counts null/empty values per column.
- Requires no third-party dependencies.

## Usage

```bash
python inspect_csv.py data.csv
```

## Example output

```text
Rows: 4
Columns: 3

Column: id
  Type: int
  Null/empty: 0
  Non-empty: 4

Column: price
  Type: float
  Null/empty: 1
  Non-empty: 3

Column: name
  Type: string
  Null/empty: 0
  Non-empty: 4
```

## Requirements

- Python 3
- Standard library only
