"""Expense Tracker: add, view and summarise expenses saved in a CSV file."""
import csv
import os
from datetime import date, datetime
from calendar import monthrange

FIELDS = ["date", "category", "amount"]


def get_file_path():
    """In Google Colab, save to Google Drive so data survives a restart."""
    try:
        from google.colab import drive
    except ImportError:
        return "expenses.csv"            # running on your own computer
    try:
        drive.mount("/content/drive")
        return "/content/drive/MyDrive/expenses.csv"
    except Exception:
        print("Drive not connected: data will be lost when Colab restarts.")
        return "expenses.csv"


def load_expenses(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="") as f:
        return [{**row, "amount": float(row["amount"])}
                for row in csv.DictReader(f)]


def save_expenses(expenses, path):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses, day, category, amount):
    """Validate the input, then add one expense."""
    day = datetime.strptime(day.strip(), "%Y-%m-%d").date().isoformat()
    category = category.strip().title()
    amount = round(float(amount), 2)
    if not category:
        raise ValueError("category cannot be empty")
    if not 0 < amount < float("inf"):
        raise ValueError("amount must be a positive number")
    expenses.append({"date": day, "category": category, "amount": amount})


def show_all(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    print(f"{'No.':<5}{'Date':<13}{'Category':<15}{'Amount (Rs)':>12}")
    print("-" * 45)
    for i, e in enumerate(sorted(expenses, key=lambda e: e["date"]), 1):
        print(f"{i:<5}{e['date']:<13}{e['category']:<15}{e['amount']:>12,.2f}")


def category_totals(expenses):
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
    return dict(sorted(totals.items(), key=lambda t: t[1], reverse=True))


def show_category_totals(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    print(f"{'Category':<15}{'Total (Rs)':>12}")
    print("-" * 27)
    for category, total in category_totals(expenses).items():
        print(f"{category:<15}{total:>12,.2f}")


def month_summary(expenses, month, today=None):
    """month is 'YYYY-MM'. For the current month, average over days so far."""
    today = today or date.today()
    first = datetime.strptime(month, "%Y-%m").date()
    items = [e for e in expenses if e["date"].startswith(first.strftime("%Y-%m"))]
    if not items:
        print("No expenses for", month)
        return
    if (first.year, first.month) == (today.year, today.month):
        days = max(today.day, int(max(e["date"] for e in items)[-2:]))
    else:
        days = monthrange(first.year, first.month)[1]
    total = sum(e["amount"] for e in items)
    top, top_total = next(iter(category_totals(items).items()))
    print(f"SUMMARY FOR {first:%B %Y}")
    print(f"Number of expenses : {len(items)}")
    print(f"Total spent        : Rs {total:,.2f}")
    print(f"Highest category   : {top} (Rs {top_total:,.2f})")
    print(f"Average per day    : Rs {total / days:,.2f} (over {days} days)")


SAMPLES = [
    ("2026-12-01", "Rent", 8000), ("2026-12-02", "Food", 250),
    ("2026-12-03", "Travel", 120), ("2026-12-04", "Groceries", 1450),
    ("2026-12-05", "Entertainment", 500), ("2026-12-06", "Food", 380),
    ("2026-12-08", "Bills", 999), ("2026-12-09", "Travel", 200),
    ("2026-12-10", "Health", 650), ("2026-12-11", "Food", 180),
    ("2026-12-13", "Shopping", 2200), ("2026-12-14", "Groceries", 920),
    ("2026-12-15", "Bills", 1350), ("2026-12-17", "Travel", 340),
    ("2026-12-18", "Food", 420), ("2026-12-20", "Entertainment", 600),
]


def add_samples(expenses, path):
    """Add the sample data only when the file is empty (no duplicates)."""
    if not expenses:
        for sample in SAMPLES:
            add_expense(expenses, *sample)
        save_expenses(expenses, path)


def menu(expenses, path):
    while True:
        print("\n1.Add  2.Show all  3.Category totals  4.Month summary  5.Exit")
        choice = input("Choose 1-5: ").strip()
        try:
            if choice == "1":
                day = input("Date (YYYY-MM-DD, blank = today): ")
                add_expense(expenses, day.strip() or date.today().isoformat(),
                            input("Category: "), input("Amount: "))
                save_expenses(expenses, path)
                print("Saved.")
            elif choice == "2":
                show_all(expenses)
            elif choice == "3":
                show_category_totals(expenses)
            elif choice == "4":
                month = input("Month (YYYY-MM, blank = this month): ").strip()
                month_summary(expenses, month or f"{date.today():%Y-%m}")
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Please enter a number from 1 to 5.")
        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    path = get_file_path()
    expenses = load_expenses(path)
    add_samples(expenses, path)
    menu(expenses, path)
