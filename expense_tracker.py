expenses = []

while True:

    print("1. Add Expense")
    print("2. View Expense")
    print("3. Total Expense")
    print("4. Delete Expense")
    print("5. Category Total")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        amount = int(input("Enter amount: "))
        category = input("Enter category: ")

        expense = (amount, category)

        expenses.append(expense)

        print("Expense Added")

    elif choice == "2":

        print("Expense List:")

        for expense in expenses:
            print(expense)

    elif choice == "3":

        total = 0

        for expense in expenses:
            total = total + expense[0]

        print("Total Expense:", total)

    elif choice == "4":

        print("Expense List:")

        for i, expense in enumerate(expenses):
            print(i, expense)

        index = int(input("Enter expense number to delete: "))

        del expenses[index]

        print("Expense Deleted")

    elif choice == "5":

        category_name = input("Enter category: ")

        total = 0

        for expense in expenses:

            if expense[1] == category_name:
                total = total + expense[0]

        print("Category Total:", total)

    elif choice == "6":

        print("Program Ended")

        break

    else:
        print("Invalid Choice")       
