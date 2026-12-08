"""Task 5: Find the largest expense."""
expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]
if expenses:
    highest = expenses[0]
    for expense in expenses[1:]:
        if expense["amount"] > highest["amount"]:
            highest = expense
    print("Category:", highest["category"])
    print(f"Amount : Rp{highest['amount']}")
else:
    print("No expenses recorded.")
