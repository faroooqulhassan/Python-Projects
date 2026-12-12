import json
from datetime import datetime
expenses = []
FILE_NAME = "expenses.json"
# Load Expenses from JSON File
def load_expenses():
    global expenses
    try:
        with open(FILE_NAME, "r") as file:
            expenses = json.load(file)
            if not isinstance(expenses, list):
                print("Invalid data format in expenses file.")
                expenses = []
    except FileNotFoundError:
        expenses = []
    except json.JSONDecodeError:
        print("Error: Expenses file contains invalid JSON.")
        expenses = []
# Save Expenses to JSON File
def save_expenses():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(expenses, file, indent=4)
    except OSError:
        print("Error: Unable to save expenses.")
# Add Expense
def add_expense():
    expense_id = max(
        (expense["id"] for expense in expenses),
        default=0
    ) + 1
    title = input("Enter expense title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    try:
        amount = float(input("Enter expense amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return
    if amount <= 0:
        print("Amount must be greater than zero.")
        return
    date = input("Enter expense date (YYYY-MM-DD): ").strip()
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date. Use YYYY-MM-DD.")
        return
    category = input("Enter expense category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return
    expenses.append({
        "id": expense_id,
        "title": title,
        "amount": amount,
        "date": date,
        "category": category
    })
    save_expenses()
    print("Expense added successfully.")
# View Expenses
def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return
    for expense in expenses:
        print("--------------------")
        print(f"ID: {expense['id']}")
        print(f"Title: {expense['title']}")
        print(f"Amount: {expense['amount']}")
        print(f"Date: {expense['date']}")
        print(f"Category: {expense['category']}")
# Search Expense
def search_expense():
    if not expenses:
        print("No expenses recorded.")
        return
    try:
        search_id = int(input("Enter ID to search: "))
    except ValueError:
        print("Invalid ID.")
        return
    for expense in expenses:
        if expense["id"] == search_id:
            print("Expense Found!")
            print(expense)
            return
    print("Expense not found.")
# Delete Expense
def delete_expense():
    if not expenses:
        print("No expenses recorded.")
        return
    try:
        delete_id = int(input("Enter ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return
    for expense in expenses:
        if expense["id"] == delete_id:
            confirmation = input(
                "Type 'yes' to confirm deletion: "
            ).strip().lower()
            if confirmation != "yes":
                print("Deletion cancelled.")
                return
            expenses.remove(expense)
            save_expenses()
            print("Expense deleted successfully.")
            return
    print("Expense not found.")
# Category-wise Expenses
def category_wise_expenses():
    if not expenses:
        print("No expenses recorded.")
        return
    category = input("Enter category to view expenses: ").strip()
    if not category:
        print("Category cannot be empty.")
        return
    total = 0
    found = False
    for expense in expenses:
        if expense["category"].lower() == category.lower():
            print("--------------------")
            print("Title:", expense["title"])
            print("Amount:", expense["amount"])
            print("Date:", expense["date"])
            print("Category:", expense["category"])

            total += expense["amount"]
            found = True
    if found:
        print("Total expenses in", category, ":", total)
    else:
        print("Record not found.")
# Total Expenses
def total_expenses():
    if not expenses:
        print("No expense record found.")
        return
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print("--------------------")
    print("Total Expenses:", total)
# Monthly Expenses
def monthly_expenses():
    if not expenses:
        print("No expenses recorded.")
        return
    month = input("Enter month (YYYY-MM): ").strip()
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month format. Use YYYY-MM.")
        return
    total = 0
    found = False
    for expense in expenses:
        if expense["date"].startswith(month):
            print("--------------------")
            print("Title:", expense["title"])
            print("Amount:", expense["amount"])
            print("Date:", expense["date"])
            print("Category:", expense["category"])

            total += expense["amount"]
            found = True
    if found:
        print("--------------------")
        print("Monthly Total:", total)
    else:
        print("No expenses found for this month.")
# Highest Expense
def highest_expense():
    if not expenses:
        print("No expenses recorded.")
        return
    highest = expenses[0]
    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense
    print("====================")
    print("Highest Expense")
    print("====================")
    print("ID:", highest["id"])
    print("Title:", highest["title"])
    print("Amount:", highest["amount"])
    print("Date:", highest["date"])
    print("Category:", highest["category"])
# Main Menu
def main():
    load_expenses()
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expense")
        print("4. Delete Expense")
        print("5. Category-wise Expenses")
        print("6. Total Expenses")
        print("7. Monthly Expenses")
        print("8. Highest Expense")
        print("9. Exit")
        choice = input("Enter your choice (1-9): ")
        if not choice.isdigit() or not 1 <= int(choice) <= 9:
            print("Invalid choice. Enter a number between 1 and 9.")
            continue
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_expense()
        elif choice == "4":
            delete_expense()
        elif choice == "5":
            category_wise_expenses()
        elif choice == "6":
            total_expenses()
        elif choice == "7":
            monthly_expenses()
        elif choice == "8":
            highest_expense()
        elif choice == "9":
            print("Exiting Expense Tracker. Goodbye!")
            break
main()