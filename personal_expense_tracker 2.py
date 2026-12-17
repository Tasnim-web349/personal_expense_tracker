class Expense:
    def __init__(self,category,amount):
        self.category = category
        self.amount = amount

expenses = [
    Expense("Rent",45000),
    Expense("Food",20000),
    Expense("Bills",30000)
]
total =0
for expense in expenses:
    total += expense.amount

print("Total expenses:",total)