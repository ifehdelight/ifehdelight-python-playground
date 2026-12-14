# Ifehdelight Python Playground

A collection of small, hands-on Python projects for learning by building — each one practices a few fundamentals, from input and control flow to JSON file storage. Projects are added as concepts are learned.

## Projects

| Project | What it does | Concepts explored |
|---|---|---|
| [**Mini Calculator**](calculator/calculator.py) | Takes two numbers and reports their sum, difference, product, and quotient, with a check for division by zero. | Numeric input, arithmetic, conditionals |
| [**Contact Book**](contact-book/contact.py) | Menu-driven contacts: add, view, search by name or phone, update, and delete. Saved to `contacts.json`, with duplicate-phone and empty-input checks. | Functions, lists of dicts, loops, JSON persistence, error handling |
| [**Even Number Filter**](evennumbers/even.py) | Filters 1–10 to show only the even values. | Lists, modulo operator, list comprehension |
| [**Expense Tracker**](inventory/inventory.py) | Menu-driven expenses (in `inventory/`): add, view, search by name/category, total spending, per-category summary, and delete by ID. Saved to `expenses.json`. | Functions, dicts, JSON persistence, aggregation, input validation |
| [**Number Guessing Game**](guessgame/guessgame.py) | Picks a secret number from 1–20 and gives higher-or-lower hints until you guess it. | `random`, loops, conditionals, input |
| [**Password Generator**](password-generator/password.py) | Builds a password of a requested length from letters, digits, and punctuation. | `string` module, `random.choice`, generator expressions |
| [**Student Management**](student-management/portal.py) | Placeholder — `portal.py` is still empty. | — |
| [**Task Manager**](task-manager/task.py) | Menu to add, view, and delete tasks, with an option to save them to `task.txt`. | Lists and dicts, loops, list comprehension, file writing |

## Running

Requires Python 3. From the repository root:

```bash
python3 calculator/calculator.py
```

Swap in another project's main file (use `python` instead of `python3` if that's what your system uses). Projects that save data (`contacts.json`, `expenses.json`, `task.txt`) create those files in the directory you run them from.

## Author

[ifehdelight](https://github.com/ifehdelight)
