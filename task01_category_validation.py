questions/task01_category_validation.py"""Task 1: Validate an expense category."""
VALID_CATEGORIES = ["Food and Beverage", "Transportation", "Payment and Installation", "Entertainment", "Others"]
category = input("Enter expense category: ").strip()
if category in VALID_CATEGORIES:
    print("Category accepted.")
else:
    print("Invalid category!")
