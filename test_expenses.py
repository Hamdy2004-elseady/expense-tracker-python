"""Small checks for expenses.py. Run: python3 test_expenses.py"""

import os
import tempfile

from expenses import add_expense, by_category, delete_expense, load_expenses, save_expenses, total


def test_add_and_total():
    expenses = []
    add_expense(expenses, "Lunch", 30, "food")
    add_expense(expenses, "Bus", 10, "transport")
    assert len(expenses) == 2
    assert total(expenses) == 40
    assert total(expenses, "food") == 30


def test_categories():
    expenses = []
    add_expense(expenses, "Lunch", 30, "food")
    add_expense(expenses, "Dinner", 20, "food")
    add_expense(expenses, "Bus", 10, "transport")
    assert by_category(expenses) == {"food": 50, "transport": 10}


def test_delete():
    expenses = []
    add_expense(expenses, "Lunch", 30, "food")
    add_expense(expenses, "Bus", 10, "transport")
    removed = delete_expense(expenses, 1)
    assert removed["title"] == "Lunch"
    assert len(expenses) == 1


def test_bad_input():
    expenses = []
    for bad in [("", 10, "food"), ("Lunch", 0, "food"), ("Lunch", 10, "travel")]:
        try:
            add_expense(expenses, *bad)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for %r" % (bad,))
    assert expenses == []


def test_save_and_load():
    expenses = []
    add_expense(expenses, "Lunch", 30, "food")
    handle, path = tempfile.mkstemp(suffix=".json")
    os.close(handle)
    try:
        save_expenses(expenses, path)
        assert load_expenses(path) == expenses
    finally:
        os.remove(path)


if __name__ == "__main__":
    tests = [value for name, value in sorted(globals().items()) if name.startswith("test_")]
    for test in tests:
        test()
        print("ok  %s" % test.__name__)
    print("%d tests passed" % len(tests))
