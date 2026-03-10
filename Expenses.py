expenses = []
while True:
    print("1. add your expensees")
    print("2. view your expenses")
    print("3. Total expenses")
    print("4. exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = int(input("Enter your amount: "))
        expenses.append(amount)
        print("Expenses added")

    elif choice == "2":
        for i in expenses:
            print("Your expenses: ")
            print("$",i)

    elif choice == "3":
        total = 0
        for i in expenses:
            total+=i
        print("Total expenses: $",total)

    elif choice == "4":
        print("Thank you for using this application")
        break