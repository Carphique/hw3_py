class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return Number(self.value + other.value)

    def __sub__(self, other):
        return Number(self.value - other.value)

    def __mul__(self, other):
        return Number(self.value * other.value)

    def __truediv__(self, other):
        if other.value == 0:
            return "Помилка: Ділення на нуль!"
        return Number(self.value / other.value)

    def __str__(self):
        return str(self.value)

n1 = Number(10)
n2 = Number(5)
res = n1 + n2
print(f"Результат: {res}")