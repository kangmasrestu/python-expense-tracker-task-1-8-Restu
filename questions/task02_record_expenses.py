"""Task 2: Record five expenses as dictionaries in a list."""
expenses = []
for number in range(1, 6):
    print(f"Expense {number}")
    category = input("Category: ").strip()
    while True:
        try:
            amount = int(input("Amount (Rp): "))
            if amount < 0:
                print("Amount cannot be negative.")
                continue
            break
        except ValueError:
            print("Please enter a whole number.")
    expenses.append({"category": category, "amount": amount})
print("Recorded expenses:")
print(expenses)
