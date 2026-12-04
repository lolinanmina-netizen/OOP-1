from abc import ABC, abstractmethod

class Hero:
    def __init__(self, name, lvl, hp):
        self.name = name
        self.lvl = lvl
        self.hp = hp

    def action(self):
        print(f"{self.name} готов к бою!")


class MageHero(Hero):
    def __init__(self, name, lvl, hp, mp):
        super().__init__(name, lvl, hp)
        self.mp = mp

    def action(self):
        print(f"Маг {self.name} кастует заклинание! MP: {self.mp}")


class WarriorHero(MageHero):
    def action(self):
        print(f"Воин {self.name} рубит мечом! Уровень: {self.lvl}")


class BankAccount:
    def __init__(self, hero, balance, password):
        self.hero = hero
        self._balance = balance
        self.__password = password
        self.bank_name = "Simba"

    def login(self, password):
        return self.__password == password

    @property
    def full_info(self):
        return (
            f"Герой: {self.hero.name} | "
            f"Уровень: {self.hero.lvl} | "
            f"Баланс: {self._balance} SOM"
        )

    def get_bank_name(self):
        return self.bank_name

    def bonus_for_level(self):
        return self.hero.lvl * 10

    def __str__(self):
        return f"{self.hero.name} | Баланс: {self._balance} SOM"

    def __add__(self, other):
        if type(self.hero) == type(other.hero):
            return self._balance + other._balance
        else:
            return "Ошибка: Нельзя сложить счета героев разных классов!"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented

        return (
            type(self.hero) == type(other.hero)
            and self.hero.lvl == other.hero.lvl
        )


mag1 = MageHero("Merlin", 50, 100, 150)
mag2 = MageHero("Kitana", 50, 120, 200)
warrior = WarriorHero("Bilgeits", 89, 2000, 0)


acc1 = BankAccount(mag1, 5000, "12394")
acc2 = BankAccount(mag2, 3000, "56798")
acc3 = BankAccount(warrior, 20000000, "9999")


mag1.action()
warrior.action()

print(acc1)
print(acc2)

print("Банк:", acc1.get_bank_name())
print("Бонус за уровень:", acc1.bonus_for_level(), "SOM")

print("\n=== Проверка __add__ ===")

print("Сумма счетов двух магов:", acc1 + acc2)
print("Сумма мага и воина:", acc1 + acc3)

print("\n=== Проверка __eq__ ===")

print("Mage1 == Mage2 ?", acc1 == acc2)
print("Mage1 == Warrior ?", acc1 == acc3)
