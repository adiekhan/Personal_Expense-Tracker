"""Smart Personal Expense Tracker - command line menu."""
import asyncio
from datetime import date, datetime

from pydantic import ValidationError

from expense_tracker.api import convert_totals
from expense_tracker.models import Category
from expense_tracker.reports import CategoryReport, MonthlyReport, SummaryReport
from expense_tracker.storage import JSONStorage
from expense_tracker.tracker import ExpenseTracker

MENU = """
===== SMART EXPENSE TRACKER =====
1. Add expense
2. View all expenses
3. Delete expense
4. Reports
5. Total for a month
6. Convert totals to another currency (API)
0. Exit
"""


def choose_category() -> Category:
    cats = list(Category)
    for i, c in enumerate(cats, 1):
        print(f"  {i}. {c.value}")
    try:
        return cats[int(input("Category number: ")) - 1]
    except (ValueError, IndexError):
        print("Invalid choice, using 'Other'.")
        return Category.OTHER


def add_expense(tracker: ExpenseTracker) -> None:
    title = input("Title: ")
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Amount must be a number.")
        return
    category = choose_category()
    currency = input("Currency [PKR]: ").strip() or "PKR"
    date_text = input("Date YYYY-MM-DD [today]: ").strip()
    try:
        on_date = datetime.strptime(date_text, "%Y-%m-%d").date() if date_text else None
        expense = tracker.add_expense(title, amount, category, currency, on_date)
        print(f"Added: {expense.title} - {expense.amount} {expense.currency} (id {expense.id})")
    except ValueError:
        print("Invalid date format.")
    except ValidationError as error:
        for err in error.errors():
            print(f"Invalid {err['loc'][0]}: {err['msg']}")


def view_expenses(tracker: ExpenseTracker) -> None:
    expenses = tracker.expenses
    if not expenses:
        print("No expenses yet.")
        return
    print(f"\n{'ID':<10}{'Date':<12}{'Title':<20}{'Category':<15}{'Amount':>10}")
    for e in sorted(expenses, key=lambda x: x.date):
        print(f"{e.id:<10}{e.date!s:<12}{e.title:<20}{e.category.value:<15}"
              f"{e.amount:>10.2f} {e.currency}")


def reports(tracker: ExpenseTracker) -> None:
    for report in (SummaryReport(), CategoryReport(), MonthlyReport()):  # polymorphism
        report.show(tracker.expenses)


def monthly_total(tracker: ExpenseTracker) -> None:
    try:
        month = int(input("Month (1-12): "))
        year = int(input(f"Year [{date.today().year}]: ") or date.today().year)
        print(f"Total: {tracker.total(month=month, year=year)}")
    except ValueError:
        print("Please enter numbers only.")


def convert(tracker: ExpenseTracker) -> None:
    totals = tracker.totals_by_currency()
    if not totals:
        print("No expenses yet.")
        return
    target = input("Convert to which currency? [PKR]: ").strip() or "PKR"
    print("Contacting API...")
    result = asyncio.run(convert_totals(totals, target))
    for currency, value in result.items():
        shown = f"{value} {target.upper()}" if value is not None else "rate unavailable"
        print(f"  {totals[currency]} {currency} -> {shown}")


def main() -> None:
    tracker = ExpenseTracker(JSONStorage("data/expenses.json"))
    actions = {
        "1": add_expense, "2": view_expenses, "4": reports,
        "5": monthly_total, "6": convert,
    }
    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "3":
            if tracker.delete_expense(input("Expense id: ").strip()):
                print("Deleted.")
            else:
                print("ID not found.")
        elif choice in actions:
            actions[choice](tracker)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
