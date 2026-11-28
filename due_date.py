import datetime


def due_date(days):
    if days < 0:
        return None
    today = datetime.date.today()
    result = today + datetime.timedelta(days=days)
    return result.strftime("%d.%m.%Y")


days = int(input("Enter days: "))

result = due_date(days)

if result is None:
    print("Invalid date")
else:
    print(f"Deadline {result}")
