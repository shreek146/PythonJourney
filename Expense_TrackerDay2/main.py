def get_Expenses():
    ExpenseName = (input("Enter the name of expense: "))   #By default the input is stored as a string
    ExpenseAmount = float(input("Enter the amount of expense: "))  #takes floating(numbers as input) input strictly
    ExpenseCategory = (input("Enter the category of expense: "))
    return ExpenseName, ExpenseAmount, ExpenseCategory

def display_expenses(ExpenseName, ExpenseAmount, ExpenseCategory):
    print("\n--Expense Summary--") #\n known as the escape character, This is an Headline of output
    print(f"Expense Name: {ExpenseName}")  #'f' allows to use variables inside the print statement
    print(f"Expense Amount: rs {ExpenseAmount:.2f}") #'2f'used to forma the floating value to 2 digits
    print(f"Expense Category: {ExpenseCategory}") 

def main():
    ExpenseName, ExpenseAmount, ExpenseCategory = get_Expenses()  #function call to get_Expenses
    display_expenses(ExpenseName, ExpenseAmount, ExpenseCategory)  #function call to display expenses

main()