from datetime import datetime, timedelta

class Date:
    def __init__(self, day, month, year):
        self.current_date = datetime(year, month, day)

    def __sub__(self, other):
        delta = self.current_date - other.current_date
        return abs(delta.days)

    def __add__(self, days_to_add):
        new_date = self.current_date + timedelta(days=days_to_add)
        return Date(new_date.day, new_date.month, new_date.year)

    def __str__(self):
        return self.current_date.strftime("%d.%m.%Y")

d1 = Date(10, 5, 2024)
d2 = Date(1, 5, 2024)
print(f"Різниця між датами: {d1 - d2} днів")

d3 = d2 + 10
print(f"Дата після додавання 10 днів: {d3}")