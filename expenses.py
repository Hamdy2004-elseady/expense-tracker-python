"""A small command-line expense tracker.

Course project for Python & Git. Data is kept in a JSON file so it survives
between runs. Only the standard library is used.
"""

import json
import os
import sys

DATA_FILE = "expenses.json"
CATEGORIES = ["food", "transport", "study", "bills", "other"]


def load_expenses(path=DATA_FILE):
    """Read the expense list from disk. Returns an empty list if there is none."""
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as handle:
        try:
            data = json.load(handle)
        except json.JSONDecodeError:
            print("Warning: %s is not valid JSON, starting with an empty list." % path)
            return []
    if not isinstance(data, list):
        return []
    return data


def save_expenses(expenses, path=DATA_FILE):
    """Write the expense list to disk."""
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(expenses, handle, indent=2, ensure_ascii=False)


def add_expense(expenses, title, amount, category="other"):
    """Add one expense to the list and return it."""
    if not title.strip():
        raise ValueError("title cannot be empty")
    if amount <= 0:
        raise ValueError("amount must be greater than zero")
    if category not in CATEGORIES:
        raise ValueError("unknown category: %s" % category)
    expense = {"title": title.strip(), "amount": round(amount, 2), "category": category}
    expenses.append(expense)
    return expense


def total(expenses, category=None):
    """Sum the expenses, optionally only for one category."""
    total_amount = 0.0
    for expense in expenses:
        if category is None or expense["category"] == category:
            total_amount += expense["amount"]
    return round(total_amount, 2)


def by_category(expenses):
    """Return a dictionary of category -> total."""
    totals = {}
    for expense in expenses:
        name = expense["category"]
        totals[name] = round(totals.get(name, 0.0) + expense["amount"], 2)
    return totals


def delete_expense(expenses, number):
    """Delete the expense at a 1-based position. Returns the removed expense."""
    if number < 1 or number > len(expenses):
        raise ValueError("there is no expense number %d" % number)
    return expenses.pop(number - 1)


def print_expenses(expenses):
    """Print the expense list as a numbered table."""
    if not expenses:
        print("No expenses yet.")
        return
    print("%-4s %-25s %-10s %8s" % ("#", "Title", "Category", "Amount"))
    for number, expense in enumerate(expenses, start=1):
        print("%-4d %-25s %-10s %8.2f" % (
            number, expense["title"], expense["category"], expense["amount"]))
    print("%-40s %8.2f" % ("Total", total(expenses)))


def ask_amount():
    """Ask for an amount until the user types a valid number."""
    while True:
        raw = input("Amount: ").strip()
        try:
            return float(raw)
        except ValueError:
            print("That is not a number, try again.")


def main(path=DATA_FILE):
    expenses = load_expenses(path)
    while True:
        print()
        print("1) add   2) list   3) total by category   4) delete   5) quit")
        choice = input("Choose: ").strip()
        if choice == "1":
            title = input("Title: ")
            amount = ask_amount()
            category = input("Category %s: " % "/".join(CATEGORIES)).strip() or "other"
            try:
                add_expense(expenses, title, amount, category)
            except ValueError as error:
                print("Not added: %s" % error)
            else:
                save_expenses(expenses, path)
                print("Added.")
        elif choice == "2":
            print_expenses(expenses)
        elif choice == "3":
            totals = by_category(expenses)
            if not totals:
                print("No expenses yet.")
            for name in sorted(totals):
                print("%-10s %8.2f" % (name, totals[name]))
        elif choice == "4":
            print_expenses(expenses)
            if expenses:
                try:
                    removed = delete_expense(expenses, int(input("Number to delete: ")))
                except ValueError as error:
                    print("Not deleted: %s" % error)
                else:
                    save_expenses(expenses, path)
                    print("Deleted: %s" % removed["title"])
        elif choice == "5":
            print("Bye.")
            return 0
        else:
            print("Unknown choice, type 1 to 5.")


if __name__ == "__main__":
    sys.exit(main())
