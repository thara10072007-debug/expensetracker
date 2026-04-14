import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"

CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Entertainment", "Other"]

def load_expenses():
    if os.path.exists(DATA_FILE):.
    
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def add_expense(expenses):
    print("\n--- Add Expense ---")
    name = input("Expense name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        amount = float(input("Amount (Rs): "))
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("Invalid amount.")
        return

    print("Categories:", ", ".join(f"{i+1}.{c}" for i, c in enumerate(CATEGORIES)))
    try:
        choice = int(input("Choose category (1-6): ")) - 1
        if choice < 0 or choice >= len(CATEGORIES):
            print("Invalid choice.")
            return
        category = CATEGORIES[choice]
    except ValueError:
        print("Invalid input.")
        return

    expense = {
        "name": name,
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added: {name} - Rs{amount:.2f} [{category}]")

def view_expenses(expenses):
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    total = 0
    print(f"{'#':<4} {'Name':<20} {'Amount':>10} {'Category':<15} {'Date':<18}")
    print("-" * 70)
    for i, e in enumerate(expenses):
        print(f"{i+1:<4} {e['name']:<20} Rs{e['amount']:>8.2f} {e['category']:<15} {e['date']:<18}")
        total += e['amount']
    print("-" * 70)
    print(f"{'TOTAL':<4} {'':<20} Rs{total:>8.2f}")

def summary_by_category(expenses):
    print("\n--- Summary by Category ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    cat_totals = {}
    for e in expenses:
        cat = e["category"]
        cat_totals[cat] = cat_totals.get(cat, 0) + e["amount"]

    total = sum(cat_totals.values())
    print(f"{'Category':<20} {'Amount':>10} {'% of Total':>12}")
    print("-" * 45)
    for cat, amt in sorted(cat_totals.items(), key=lambda x: -x[1]):
        pct = (amt / total * 100) if total else 0
        bar = "#" * int(pct / 5)
        print(f"{cat:<20} Rs{amt:>8.2f}  {pct:>6.1f}%  {bar}")
    print("-" * 45)
    print(f"{'TOTAL':<20} Rs{total:>8.2f}")

def delete_expense(expenses):
    view_expenses(expenses)
    if not expenses:
        return
    try:
        idx = int(input("\nEnter # to delete (0 to cancel): ")) - 1
        if idx == -1:
            return
        if 0 <= idx < len(expenses):
            removed = expenses.pop(idx)
            save_expenses(expenses)
            print(f"Deleted: {removed['name']} - Rs{removed['amount']:.2f}")
        else:
            print("Invalid number.")
    except ValueError:
        print("Invalid input.")

def search_expenses(expenses):
    keyword = input("\nSearch by name or category: ").strip().lower()
    results = [e for e in expenses if keyword in e["name"].lower() or keyword in e["category"].lower()]
    if results:
        print(f"\nFound {len(results)} result(s):")
        for e in results:
            print(f"  {e['name']} - Rs{e['amount']:.2f} [{e['category']}] on {e['date']}")
    else:
        print("No matching expenses found.")

def main():
    expenses = load_expenses()
    print("=" * 40)
    print("   EXPENSE TRACKER - Python Project")
    print("=" * 40)

    while True:
        print("\n--- MENU ---")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Summary by category")
        print("4. Delete an expense")
        print("5. Search expenses")
        print("6. Exit")

        choice = input("\nEnter choice (1-6): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            summary_by_category(expenses)
        elif choice == "4":
            delete_expense(expenses)
        elif choice == "5":
            search_expenses(expenses)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
