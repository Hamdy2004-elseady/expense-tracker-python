# Expense Tracker

A small command-line expense tracker written in Python, using only the standard
library. It was built as the course project for the Python & Git course.

You add expenses while the program runs, it keeps them in a JSON file, and it
shows the total and the total per category.

## What it does

- Add an expense with a title, an amount and a category (food, transport, study, bills, other)
- List all expenses in a numbered table with the total
- Show the total for each category
- Delete an expense by its number
- Save everything to `expenses.json`, so the list is still there next time

## How to run it

```
python3 expenses.py
```

Then pick a number from the menu. The data file `expenses.json` is created in
the same folder on the first save.

## Tests

```
python3 test_expenses.py
```

The tests use plain `assert` and need no extra packages. They cover adding
expenses, totals per category, deleting, rejecting bad input, and saving and
loading the file.

## Files

| File | What it is |
| --- | --- |
| `expenses.py` | The program: the menu and all the functions |
| `test_expenses.py` | Checks for the main functions |
| `.gitignore` | Keeps `__pycache__` and the local `expenses.json` out of the repo |
| `README.md` | This file |

## What I practised

Functions and separating logic from input, lists and dictionaries, `if/elif/else`,
reading and writing JSON files, handling bad input with `try/except`, and using
Git: small commits, a `.gitignore`, and pushing a repository to GitHub.
