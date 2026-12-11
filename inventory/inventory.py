
import json
import os

FILE_NAME = "expenses.json"


# ===== LOAD EXPENSES =====

def load_expenses():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not load saved expenses.")
            return []

    return []


# ===== SAVE EXPENSES =====

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# ===== ADD EXPENSE =====

def add_expense(expenses):
    name = input("Enter the name of the expense: ")

    try:
        amount = float(input("Enter amount spent: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Amount must be a number.")
        return

    category = input("Enter category: ")
    date = input("Enter date: ")
    description = input("Enter description: ")

    expense_id = max(
        (expense["id"] for expense in expenses),
        default=0
    ) + 1

    expenses.append({
        "id": expense_id,
        "name": name,
        "amount": amount,
        "category": category,
        "date": date,
        "description": description
    })

    save_expenses(expenses)
    print("Expense added successfully.")


# ===== VIEW EXPENSES =====

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(
            f"ID: {expense['id']} | "
            f"{expense['name']} | "
            f"{expense['amount']:.2f} | "
            f"{expense['category']} | "
            f"{expense['date']}"
        )


# ===== SEARCH EXPENSE =====

def search_expense(expenses):
    keyword = input("Search by name or category: ").lower()

    found = [
        expense for expense in expenses
        if keyword in expense["name"].lower()
        or keyword in expense["category"].lower()
    ]

    if not found:
        print("No matching expense found.")
        return

    for expense in found:
        print(
            f"ID: {expense['id']} | "
            f"{expense['date']} | "
            f"{expense['name']} | "
            f"{expense['category']} | "
            f"{expense['amount']:.2f}"
        )


# ===== CALCULATE TOTAL =====

def calculate_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total spent: {total:.2f}")


# ===== CATEGORY SUMMARY =====

def category_summary(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    summary = {}

    for expense in expenses:
        category = expense["category"]
        summary[category] = (
            summary.get(category, 0) + expense["amount"]
        )

    print("\n--- CATEGORY SUMMARY ---")

    for category, total in summary.items():
        print(f"{category}: {total:.2f}")


# ===== DELETE EXPENSE =====

def delete_expense(expenses):
    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses(expenses)

    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Please enter a valid ID.")
        return

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            print("Expense deleted successfully.")
            return

    print("Expense ID not found.")


# ===== MAIN PROGRAM =====

def main():
    expenses = load_expenses()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expenses")
        print("4. Calculate Total")
        print("5. Category Summary")
        print("6. Delete Expense")
        print("7. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            search_expense(expenses)

        elif choice == "4":
            calculate_total(expenses)

        elif choice == "5":
            category_summary(expenses)

        elif choice == "6":
            delete_expense(expenses)

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
