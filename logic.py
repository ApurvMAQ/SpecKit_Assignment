from datetime import date


def add_expense(expenses, amount, category, description=""):
    next_id = 1
    if expenses:
        existing_ids = [item.get("id", 0) for item in expenses]
        next_id = max(existing_ids) + 1

    expense = {
        "id": next_id,
        "amount": float(amount),
        "category": category,
        "date": date.today().isoformat(),
        "description": description,
    }
    expenses.append(expense)
    return expense


def compute_summary(expenses):
    total = 0.0
    breakdown = {}

    for expense in expenses:
        amount = float(expense.get("amount", 0.0))
        total += amount
        category = expense.get("category", "")
        breakdown[category] = breakdown.get(category, 0.0) + amount

    return {"total": total, "breakdown": breakdown}


def filter_expenses(expenses, category=None):
    if category is None or category == "":
        return list(expenses)

    normalized = category.strip().lower()
    return [expense for expense in expenses if expense.get("category", "").strip().lower() == normalized]
