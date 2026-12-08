"""Task 6: Find all expenses matching a category."""
expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
    {"category": "Food and Beverage", "amount": 30000},
]
category_to_find = input("Search category: ").strip()
found = False
for expense in expenses:
    if expense["category"].lower() == category_to_find.lower():
        print(f"{expense['category']} : Rp{expense['amount']}")
        found = True
if not found:
    print("Expense not found.")
