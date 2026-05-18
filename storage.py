import json
import os

EXPENSES_FILE = "expenses.json"


def load_expenses(file_path: str = EXPENSES_FILE):
    if not os.path.exists(file_path):
        return []

    with open(file_path, "r", encoding="utf-8") as handle:
        try:
            data = json.load(handle)
        except json.JSONDecodeError as exc:
            raise ValueError("expenses.json is corrupted") from exc

    if not isinstance(data, list):
        raise ValueError("expenses.json is corrupted")

    for idx, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"expenses.json is corrupted at item {idx}")

    return data


def save_expenses(expenses, file_path: str = EXPENSES_FILE):
    with open(file_path, "w", encoding="utf-8") as handle:
        json.dump(expenses, handle, indent=2)
        handle.write("\n")
