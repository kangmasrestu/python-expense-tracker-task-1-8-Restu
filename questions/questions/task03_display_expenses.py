"""Task 3: Display expenses with a sequence number."""
expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]
for number, expense in enumerate(expenses, start=1):
    print(number, expense["category"], expense["amount"])
