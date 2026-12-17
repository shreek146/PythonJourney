print("------ Daily Expense Tracker ------")

budget = float(input("Enter daily budget: "))
name = input("Enter expense name: ").strip()
amount = float(input("Enter expense amount: "))
category = input("Enter category (Food/Travel/Shopping/Other): ").strip().lower()

if budget <= 0:
    print("Invalid budget")

elif amount <= 0:
    print("Invalid expense amount")

else:
    if category == "food":
        category = "Food"
    elif category == "travel":
        category = "Travel"
    elif category == "shopping":
        category = "Shopping"
    else:
        category = "Other"

    remaining = budget - amount

    if amount > budget:
        status = "Budget exceeded"
    elif amount == budget:
        status = "Budget fully utilized"
    else:
        status = "Within budget"

    print("\n------ Expense Summary ------")
    print(f"Expense: {name}")
    print(f"Category: {category}")
    print(f"Daily budget: Rs. {budget:.2f}")
    print(f"Amount: Rs. {amount:.2f}")
    print(f"Remaining budget: Rs. {remaining:.2f}")
    print(f"Status: {status}")
    print("-----------------------------------")