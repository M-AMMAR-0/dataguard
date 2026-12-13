from project import validate_row, save_good_rows, build_report


def test_validate_row_good():
    row = {"order_id": "1", "name": "Ali", "email": "ali@mail.com", "amount": "2500"}
    assert validate_row(row) == []


def test_validate_row_missing_name():
    row = {"order_id": "2", "name": "", "email": "sara@mail.com", "amount": "1800"}
    assert validate_row(row) == ["Missing Name"]


def test_validate_row_spaces_only_name():
    row = {"order_id": "3", "name": "   ", "email": "sara@mail.com", "amount": "1800"}
    assert validate_row(row) == ["Missing Name"]


def test_validate_row_bad_email():
    row = {"order_id": "4", "name": "Ahmed", "email": "ahmed.mail.com", "amount": "500"}
    assert validate_row(row) == ["Invalid Email"]


def test_validate_row_double_at():
    row = {"order_id": "5", "name": "Hina", "email": "hina@@mail.com", "amount": "1200"}
    assert validate_row(row) == ["Invalid Email"]


def test_validate_row_negative_amount():
    row = {"order_id": "6", "name": "Bilal", "email": "bilal@mail.com", "amount": "-20"}
    assert validate_row(row) == ["Invalid Amount"]


def test_validate_row_zero_amount():
    row = {"order_id": "7", "name": "Zara", "email": "zara@mail.com", "amount": "0"}
    assert validate_row(row) == ["Invalid Amount"]


def test_validate_row_text_amount():
    row = {"order_id": "8", "name": "Usman", "email": "usman@mail.com", "amount": "abc"}
    assert validate_row(row) == ["Invalid Amount"]


def test_validate_row_many_errors():
    row = {"order_id": "9", "name": "", "email": "bad", "amount": "abc"}
    assert validate_row(row) == ["Missing Name", "Invalid Email", "Invalid Amount"]

def test_save_good_rows(tmp_path):
    db = str(tmp_path / "test.db")
    rows = [
        {"order_id": "1", "name": "Ali", "email": "ali@mail.com", "amount": "2500"},
        {"order_id": "5", "name": "Noor", "email": "noor@mail.com", "amount": "900"},
    ]
    assert save_good_rows(rows, db) == 2
    assert save_good_rows(rows, db) == 0   # same rows again: all ignored

def test_build_report():
    report = build_report(8, 2, 6)
    assert "Total rows: 8" in report
    assert "Loaded: 2" in report
    assert "Rejected: 6" in report
    assert "25%" in report


def test_build_report_empty():
    assert build_report(0, 0, 0) == "No rows found."
