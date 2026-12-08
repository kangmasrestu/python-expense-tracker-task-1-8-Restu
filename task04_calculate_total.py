"""Task 4: Calculate the sum of expense amounts."""
expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]
total = 0
for expense in expenses:
    total += expense["amount"]
print(f"Total Expense: Rp{total}")
