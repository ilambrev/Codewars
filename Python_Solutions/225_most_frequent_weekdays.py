import calendar
from datetime import date, timedelta


def most_frequent_days(year):
    week_days = {
        "Monday": 1,
        "Tuesday": 2,
        "Wednesday": 3,
        "Thursday": 4,
        "Friday": 5,
        "Saturday": 6,
        "Sunday": 7
    }
    year_days = 366 if calendar.isleap(year) else 365
    current_day = date(year, 1, 1)
    days = {}

    for _ in range(1, year_days + 1):
        day_name = current_day.strftime("%A")
        days[day_name] = days.get(day_name, 0) + 1
        current_day += timedelta(days=1)

    max_value = max(days.values())
    return [k for k, v in sorted(days.items(), key=lambda d: (d[1], -week_days[d[0]]), reverse=True) if v == max_value]


# print(most_frequent_days(2427))
# print(most_frequent_days(2185))
# print(most_frequent_days(1770))
# print(most_frequent_days(1785))
# print(most_frequent_days(1984))
# print(most_frequent_days(2000))
