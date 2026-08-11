# Expense Tracking System (Day 4)

A menu-driven Python Expense Tracking System that stores expense records in a CSV file.

## Features

- Add new expenses with:
  - Date
  - Category
  - Amount
  - Optional note
- View all recorded expenses.
- Calculate and display the total amount spent.
- Display a category-wise spending summary.
- Automatically creates `expenses.csv` if it does not exist.
- Validates dates and expense amounts.
- Handles file errors with exception handling.
- Uses functions to keep the program organized.

## CSV Format

The application stores data in `expenses.csv` using these columns:

```text
Date,Category,Amount,Note
```

Example:

```text
2026-08-13,Food,25.50,Lunch
2026-08-13,Transport,10.00,Bus fare
```

## Requirements

- Python 3.x
- No external libraries are required.

## How to Run

Open a terminal in the project folder and run:

```bash
python expense_tracking_system.py
```

Or, on systems using `python3`:

```bash
python3 expense_tracking_system.py
```

The program automatically creates `expenses.csv` the first time it runs.

## Menu Options

1. **Add Expense** - Saves a new expense to the CSV file.
2. **View All Expenses** - Displays every expense and the total spent.
3. **Category-wise Spending Summary** - Groups expenses by category and shows the total for each category.
4. **Exit** - Closes the program.

## Concepts Used

- CSV file handling
- Lists and dictionaries
- Functions
- `while` loops
- Conditional statements
- Input validation
- Exception handling
- File handling
- `datetime` validation
