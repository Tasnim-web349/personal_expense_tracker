class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount



expenses = [
    Expense("Food", 800),
    Expense("Transportation", 500),
    Expense("Shopping", 1200)

]
total = 0
for expense in expenses:
    total += expense.amount

print("Total expenses:",total)