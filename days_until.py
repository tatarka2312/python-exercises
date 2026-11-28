import datetime


def days_until(year, month, day):
    try:
        today = datetime.date.today()
        your_day = datetime.date(year, month, day)
        result = your_day - today
    except ValueError:
        return None
    return result.days


year = int(input("Enter year: "))
month = int(input("Enter month: "))
day = int(input("Enter date: "))

result = days_until(year, month, day)

if result is None:
    print("Sorry, there isn’t a specific date, dude.")
else:
    if result < 0:
        print(f"It’s already passed {abs(result)} days ")
    elif result == 0:
        print("This is really awful today, it’s a disaster!")
    else:
        print(f"In {result} days")
