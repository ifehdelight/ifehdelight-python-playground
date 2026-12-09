import json
import os

def add_expense():
        name = input("Enter the name of the expense: ")
        try:
            amount = float(input("Enter amount spent: "))
        except ValueError:
            print("Amount must be a number.")
            return
        category = input("What category would you fit it in e.g Food, Transport, Health): ")
        date = input("Enter date: ")
        description = input("Enter description: ")
        
        expenses.append({
            "id": len(expenses) + 1,
            "name": name,
            "amount": amount,
            "category": category,
            "description": description,
            "date": date
        })
        
        print("Expense added.")
        
def view_expenses(expenses):
        if not expenses:
            print("No expenses recorded.")
        else:
            for index, expense in   enumerate(expenses, 1):
                print(f"{index}. {expense['name']} | {expense['amount']} | {expense['category']} | {expense['date']}")
            
def search_expense(expenses):
        keyword= input("Search by name or category: ").lower()
        found = [expense for expense in expenses if keyword in expense["name"].lower() or keyword in expense["category"].lower()]
        if not found:
            print("No matching expense found.")
        else:
            for expense in found:
                print(f"{expense['date']} | {expense['name']} | {expense['category']} | {expense['amount']}")
        
def calculate_total():
        total = sum(expense["amount"] for expense in expenses)
        print(f"Total spent: {total}.")
        
        
def summary(expenses):
        if not expenses:
            print("No expense recorded.")
        else:
            summary = {}
            for expense in expenses:
                summary[expense["category"]] = summary.get(expense["category"], 0) + e["amount"]
            print("\n---CATEGORY SUMMARY---")
            for cat, total in summary.items():
                print(f"{cat}: {total}")
                
expenses = []

# ===== EXPENSE TRACKER =====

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
        add_expense()

    elif choice == "2":
        view_expenses(expenses)

    elif choice == "3":
        search_expense(expenses)

    elif choice == "4":
        calculate_total()

    elif choice == "5":
        summary()

    elif choice == "6":
        pass

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
