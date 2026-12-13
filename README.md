# Ifehdelight Python Playground

A growing collection of small, hands-on Python projects. Each one explores practical programming fundamentals—from working with user input and control flow to list comprehensions and saving data to a file.

## Projects

| Project | Overview | Concepts explored | Main file |
|---|---|---|---|
| **Mini Calculator** | Accepts two numbers and reports their sum, difference, product, and quotient. Checks for division by zero. | Numeric input, arithmetic, conditionals | [`calculator.py`](calculator/calculator.py) |
| **Contact Book** | A menu-driven contact list for adding and viewing contacts, and searching by name or phone number. Contacts are saved to `contacts.json` when the runtime supports file storage. | Lists of dictionaries, loops, functions, string handling, search logic, JSON file handling | [`contact.py`](contact-book/contact.py) |
| **Even Number Filter** | Filters a sequence to display only its even values. | Lists, modulo operator, list comprehension | [`even.py`](evennumbers/even.py) |
| **Number Guessing Game** | Generates a secret number from 1 to 20 and gives higher-or-lower hints until it is guessed. | `random`, loops, conditionals, input | [`guessgame.py`](guessgame/guessgame.py) |
| **Password Generator** | Builds a password of a requested length from letters, digits, and punctuation. | Strings, `string` module, random selection, generator expressions | [`password.py`](password-generator/password.py) |
| **Task Manager** | Provides a simple menu to add, view, and delete tasks, with an option to write them to a text file. | Lists and dictionaries, loops, menu-driven logic, list comprehension, file handling | [`task.py`](task-manager/task.py) |

## Run a project

You need Python 3 installed. From the repository root, run any project with Python, for example:

```bash
python calculator/calculator.py
```

Replace the path with the main file for another project. On some systems, use `python3` instead of `python`.

## About this repository

This playground is a record of learning by building. Projects may grow over time as I practice Python concepts and add features.

## Author

[ifehdelight](https://github.com/ifehdelight)
