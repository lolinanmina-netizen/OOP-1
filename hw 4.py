
rates = {
    "KGS": 1,
    "USD": 89,
    "EUR": 96,
    "RUB": 1.2
}


class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def convert_to_kgs(self):
        rate = rates[self.currency]
        return self.amount * rate

    def __add__(self, other):
        first = self.convert_to_kgs()
        second = other.convert_to_kgs()

        total = first + second
        return Money(total, "KGS")

    def __sub__(self, other):
        first = self.convert_to_kgs()
        second = other.convert_to_kgs()

        total = first - second
        return Money(total, "KGS")

    def __mul__(self, number):
        return Money(self.amount * number, self.currency)

    def __truediv__(self, number):
        return Money(self.amount / number, self.currency)

    def __str__(self):
        return f"{self.amount} {self.currency}"


money_1 = Money(1000, "USD")
money_2 = Money(2800, "KGS")

print("Первая сумма:", money_1)
print("Вторая сумма:", money_2)

print("Перевод в сомы:", money_1.convert_to_kgs())

result_add = money_1 + money_2
print("Сложение:", result_add)

result_sub = money_1 - money_2
print("Вычитание:", result_sub)

result_mul = money_1 * 2
print("Умножение:", result_mul)

result_div = money_1 / 2
print("Деление:", result_div)
