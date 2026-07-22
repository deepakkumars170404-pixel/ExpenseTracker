import json
import os
from datetime import datetime

DATA_FILE = "expenses_data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            try:
                return json.load(file)
            except json.JSONDecodeError:
                return []
    return []

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

def add_expense(expenses):
    desc = input("Enter Expense Description: ").strip()
    category = input("Enter Category (e.g., Food, Transport, Utilities): ").strip()
    try:
        amount = float(input("Enter Amount ($): "))
    except ValueError:
        print("Invalid amount.")
        return
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    expenses.append({
        "date": date_str,
        "description": desc,
        "category": category,
        "amount": amount
    })
    save_data(expenses)
    print("Expense added successfully.")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print(f"\n{'Date':<20} | {'Category':<15} | {'Description':<20} | {'Amount'}")
    print("-" * 75)
    total = 0
    for exp in expenses:
        total += exp['amount']
        print(f"{exp['date']:<20} | {exp['category']:<15} | {exp['description']:<20} | ${exp['amount']:.2f}")
    print("-" * 75)
    print(f"Total Expenses: ${total:.2f}")

def view_by_category(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    cat = input("Enter Category to filter by: ").strip()
    filtered = [e for e in expenses if e['category'].lower() == cat.lower()]
    if not filtered:
        print(f"No expenses found for category: {cat}")
        return
    print(f"\n--- Expenses for Category: {cat} ---")
    total = 0
    for exp in filtered:
        total += exp['amount']
        print(f"{exp['date']} - {exp['description']}: ${exp['amount']:.2f}")
    print(f"Total for {cat}: ${total:.2f}")

def main():
    expenses = load_data()
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Expenses by Category")
        print("4. Exit")
        choice = input("Enter choice: ").strip()
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            view_by_category(expenses)
        elif choice == '4':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
