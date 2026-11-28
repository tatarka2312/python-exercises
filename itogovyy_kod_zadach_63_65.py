# 2026-11-25 - Итоговый код задач 63–65

expenses = []

while True:
    print("1. Add an expense")
    print("2. Show expenses")
    print("3. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        item = input("Enter name item:")
        price = int(input("Enter price: "))
        expenses.append({"item": item, "price": price})
    elif choice == "2":
        for expense in expenses:
            print(f"{expense['item']}: {expense['price']}")
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Unknown option")
