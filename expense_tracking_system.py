import csv
import os
from datetime import datetime

CSV_FILE = "expenses.csv"
FIELDNAMES = ["Date", "Category", "Amount", "Note"]


def initialize_csv():
    """Create the CSV file with headers if it does not already exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def get_non_empty(prompt):
    """Get a non-empty string from the user."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_date():
    """Get a valid date in YYYY-MM-DD format."""
    while True:
        date_text = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            return date_text
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD format.")


def get_amount():
    """Get a valid positive expense amount."""
    while True:
        try:
            amount = float(input("Enter amount: ").strip())
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            return amount
        except ValueError:
            print("Invalid amount. Please enter a number, e.g. 25.50.")


def read_expenses():
    """Read all expense records from the CSV file."""
    initialize_csv()

    expenses = []
    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    row["Amount"] = float(row["Amount"])
                    expenses.append(row)
                except (ValueError, TypeError):
                    print("Warning: Skipped an invalid expense record.")
    except OSError as error:
        print(f"Could not read the expense file: {error}")

    return expenses


def add_expense():
    """Add a new expense record to the CSV file."""
    print("\n--- Add Expense ---")

    date = get_date()
    category = get_non_empty("Enter category: ")
    amount = get_amount()
    note = input("Enter note (optional): ").strip()

    expense = {
        "Date": date,
        "Category": category,
        "Amount": f"{amount:.2f}",
        "Note": note
    }

    try:
        with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writerow(expense)
        print("Expense added successfully.")
    except OSError as error:
        print(f"Could not save the expense: {error}")


def view_expenses():
    """Display all saved expenses and the total amount spent."""
    print("\n--- All Expenses ---")
    expenses = read_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'Date':<12} {'Category':<18} {'Amount':>10}  Note")
    print("-" * 65)

    total = 0.0
    for expense in expenses:
        amount = expense["Amount"]
        total += amount
        print(
            f"{expense['Date']:<12} "
            f"{expense['Category']:<18} "
            f"{amount:>10.2f}  "
            f"{expense['Note']}"
        )

    print("-" * 65)
    print(f"{'Total spent:':<31} {total:>10.2f}")


def category_summary():
    """Display total spending for each expense category."""
    print("\n--- Category-wise Spending Summary ---")
    expenses = read_expenses()

    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}

    for expense in expenses:
        category = expense["Category"].strip()
        totals[category] = totals.get(category, 0.0) + expense["Amount"]

    print(f"{'Category':<25} {'Total Spent':>12}")
    print("-" * 40)

    for category, total in sorted(totals.items()):
        print(f"{category:<25} {total:>12.2f}")

    print("-" * 40)
    print(f"{'Overall total:':<25} {sum(totals.values()):>12.2f}")


def display_menu():
    """Display the main application menu."""
    print("\n" + "=" * 45)
    print("          EXPENSE TRACKING SYSTEM")
    print("=" * 45)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Category-wise Spending Summary")
    print("4. Exit")
    print("=" * 45)


def main():
    """Run the expense tracking application."""
    initialize_csv()
    print("Welcome to the Expense Tracking System!")

    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            print("Thank you for using the Expense Tracking System. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
