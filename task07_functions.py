"""Task 7: Organize display, total, and highest expense into functions."""
expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]
def show_expenses(expenses):
    for number, expense in enumerate(expenses, start=1):
        print(number, expense["category"], expense["amount"])

def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total

def highest_expense(expenses):
    if not expenses:
        return None
    highest = expenses[0]
    for expense in expenses[1:]:
        if expense["amount"] > highest["amount"]:
            highest = expense
    return highest

show_expenses(expenses)
print(f"Total Expense: Rp{calculate_total(expenses)}")
highest = highest_expense(expenses)
if highest is not None:
    print("Highest Expense Category:", highest["category"])
    print(f"Amount : Rp{highest['amount']}")
