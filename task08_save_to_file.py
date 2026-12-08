"""Task 8: Save expenses to data/expenses.txt."""
from pathlib import Path
expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]
# The file location works even if the script is launched from another folder.
file_path = Path(__file__).resolve().parent.parent / "data" / "expenses.txt"
file_path.parent.mkdir(parents=True, exist_ok=True)
with open(file_path, "w", encoding="utf-8") as file:
    for expense in expenses:
        file.write(f"{expense['category']},{expense['amount']}\n")
print("Expenses successfully saved.")
