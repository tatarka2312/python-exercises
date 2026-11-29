def most_expensive(expenses):
    if not expenses:
        return None

    leader = expenses[0]

    for expense in expenses:
        if expense["price"] > leader["price"]:
            leader = expense

    return leader["item"]


expenses = []

result = most_expensive(expenses)

if result is None:
    print("Empty")
else:
    print(result)


