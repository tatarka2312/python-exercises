import datetime


def is_weekend(date_text):
    try:
        dt = datetime.datetime.strptime(date_text, "%d.%m.%Y")
    except ValueError:
        return None
    return dt.weekday()


date_text = input("Enter date: ")

result = is_weekend(date_text)

if result is None:
    print("invalid date")
elif result == 5 or result == 6:
    print("Weekend")
else:
    print("Workday")
