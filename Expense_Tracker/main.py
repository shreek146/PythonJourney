ExpenseName = str(input("Enter the name of expense: "))
ExpenseAmount = float(input("Enter the amount of expense: "))
ExpenseCategory = str(input("Enter the category of expense: "))

print("\n--Expense Summary--")
print(f"Expense Name: {ExpenseName}")
print(f"Expense Amount: rs {ExpenseAmount:.2f}")
print(f"Expense Category: {ExpenseCategory}")