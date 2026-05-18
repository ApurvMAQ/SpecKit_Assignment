import argparse
import sys

from logic import add_expense, compute_summary, filter_expenses
from storage import load_expenses, save_expenses


def parse_args():
    parser = argparse.ArgumentParser(description="Personal Expense Tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new expense")
    add_parser.add_argument("--amount", "-a", required=True, help="Expense amount")
    add_parser.add_argument("--category", "-c", required=True, help="Expense category")
    add_parser.add_argument("--description", "-d", default="", help="Optional description")

    subparsers.add_parser("summary", help="Show total spending and category breakdown")

    list_parser = subparsers.add_parser("list", help="List expenses")
    list_parser.add_argument("--category", "-c", default="", help="Filter by category")

    return parser.parse_args()


def parse_amount(value):
    try:
        amount = float(value)
    except ValueError:
        raise ValueError("Amount must be a number")

    if amount <= 0:
        raise ValueError("Amount must be positive")

    return amount


def validate_category(category):
    normalized = category.strip()
    if not normalized:
        raise ValueError("Category must be non-empty")
    return normalized


def format_expenses_table(expenses):
    if not expenses:
        return "No expenses found."

    headers = ["Date", "Category", "Amount", "Description"]
    rows = []
    for expense in expenses:
        rows.append([
            expense.get("date", ""),
            expense.get("category", ""),
            f"{float(expense.get('amount', 0.0)):.2f}",
            expense.get("description", ""),
        ])

    column_widths = [len(header) for header in headers]
    for row in rows:
        for index, value in enumerate(row):
            column_widths[index] = max(column_widths[index], len(value))

    separator = "  ".join(header.ljust(column_widths[idx]) for idx, header in enumerate(headers))
    lines = [separator, "-" * len(separator)]
    for row in rows:
        line = "  ".join(value.ljust(column_widths[idx]) for idx, value in enumerate(row))
        lines.append(line)

    return "\n".join(lines)


def print_summary(expenses):
    summary = compute_summary(expenses)
    total = summary["total"]
    breakdown = summary["breakdown"]

    print(f"Total spending: {total:.2f}")
    if not breakdown:
        return

    print("Category breakdown:")
    for category, amount in sorted(breakdown.items(), key=lambda item: item[0].lower()):
        print(f"  {category}: {amount:.2f}")


def main():
    args = parse_args()

    try:
        if args.command == "add":
            amount = parse_amount(args.amount)
            category = validate_category(args.category)
            description = args.description.strip()
            expenses = load_expenses()
            expense = add_expense(expenses, amount, category, description)
            save_expenses(expenses)
            print("Expense added:")
            print(f"  {expense['date']} | {expense['category']} | {expense['amount']:.2f} | {expense['description']}")
            return 0

        expenses = load_expenses()

        if args.command == "summary":
            print_summary(expenses)
            return 0

        if args.command == "list":
            category_filter = args.category.strip() or None
            filtered = filter_expenses(expenses, category_filter)
            print(format_expenses_table(filtered))
            return 0

        raise ValueError("Unknown command")

    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
