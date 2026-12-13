# DataGuard

A command-line data quality pipeline in Python. It reads a messy CSV file, validates every row, loads the valid rows into SQLite, and quarantines the invalid rows in `rejects.csv` with the reason for each rejection.

Built as my final project for [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/).

**Video demo:** https://youtu.be/5rwjnbHfSjI

## Why

Bad rows loaded into a database make every downstream report unreliable. DataGuard is a small version of the extract, validate, load pattern used in data pipelines.

## Features

- Validates name, email (regex) and amount (must be a positive number)
- A row can fail several rules at once, and all reasons are recorded
- Rejected rows are kept in `rejects.csv`, never silently dropped
- Idempotent loading: `INSERT OR IGNORE` on the primary key means re-running adds no duplicates
- Parameterised SQL (`?` placeholders) to prevent SQL injection
- 12 pytest tests, including edge cases (spaces-only name, zero amount, empty input)

## Quick start

```bash
git clone https://github.com/<your-username>/dataguard.git
cd dataguard
pip install -r requirements.txt
python project.py
pytest test_project.py
```

## Example

Input (`orders.csv`):

```
order_id,name,email,amount
1,Ali,ali@mail.com,2500
2,,sara@mail.com,1800
3,Ahmed,ahmed.mail.com,500
4,Bilal,bilal@mail.com,-20
```

Output:

```
Total rows: 8
Loaded: 2
Rejected: 6
Success rate: 25%
```

`rejects.csv` (excerpt):

```
order_id,name,email,amount,reasons
2,,sara@mail.com,1800,Missing Name
3,Ahmed,ahmed.mail.com,500,Invalid Email
```

## Project structure

| File | Purpose |
|---|---|
| `project.py` | `main`, `validate_row`, `save_good_rows`, `build_report` |
| `test_project.py` | pytest tests for the three functions |
| `orders.csv` | sample input with deliberate errors |
| `requirements.txt` | dependencies (`pytest`) |

## Design decisions

- **Return a list of errors, not True/False**, so every problem in a row is reported at once.
- **Quarantine instead of discard**, so nothing is lost without a trace.
- **Logic separated from I/O**: only `main` touches files and prints, which keeps the functions easy to test.

## Roadmap

- [ ] Command-line arguments with `argparse` (input file, database path)
- [ ] Date validation and duplicate detection by content
- [ ] Run log table recording row counts per run
- [ ] Streaming with generators for very large files
