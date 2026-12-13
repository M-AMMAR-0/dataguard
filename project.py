import csv
import re
import sqlite3

def main():
    good_rows = []
    bad_rows = []

    with open("orders.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            errors = validate_row(row)
            if errors:
                row["reasons"] = "; ".join(errors)
                bad_rows.append(row)
            else:
                good_rows.append(row)

    loaded = save_good_rows(good_rows)

    with open("rejects.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["order_id", "name", "email", "amount", "reasons"]
        )
        writer.writeheader()
        writer.writerows(bad_rows)

    total = len(good_rows) + len(bad_rows)
    print(build_report(total, loaded, len(bad_rows)))


def validate_row(row):
    error = []

    # Name check
    name = row["name"].strip()
    if name == "":
        error.append("Missing Name")

    # Email check
    c_mail = row["email"].strip()
    matches = re.fullmatch(r"[^@]+@[^@]+\.[^@]+", c_mail)
    if not matches:
        error.append("Invalid Email")

    # Amount check
    try:
        amount = float(row["amount"])
    except ValueError:
        error.append("Invalid Amount")
    else:
        if amount <= 0:
            error.append("Invalid Amount")

    return error

def save_good_rows(rows, db_path="orders.db"):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    cursor.execute(
        "CREATE TABLE IF NOT EXISTS orders "
        "(order_id INTEGER PRIMARY KEY, name TEXT, email TEXT, amount REAL)"
    )

    inserted = 0
    for row in rows:
        cursor.execute(
            "INSERT OR IGNORE INTO orders VALUES (?, ?, ?, ?)",
            (int(row["order_id"]), row["name"].strip(), row["email"].strip(), float(row["amount"])),
        )
        inserted += cursor.rowcount

    connection.commit()
    connection.close()
    return inserted

def build_report(total, loaded, rejected):
    if total == 0:
        return "No rows found."
    percent = loaded / total * 100
    return (
        f"Total rows: {total}\n"
        f"Loaded: {loaded}\n"
        f"Rejected: {rejected}\n"
        f"Success rate: {percent:.0f}%"
    )

if __name__ == "__main__":
    main()
