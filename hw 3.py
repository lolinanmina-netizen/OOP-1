
from abc import ABC, abstractmethod


# Родительский абстрактный класс
class Hero(ABC):
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.__health = health
        self.strength = strength

    def greet(self):
        print(f"Привет, я {self.name}, мой уровень {self.level}")

    def rest(self):
        self.__health += 1
        print(f"{self.name} отдыхает")
        print(f"Здоровье увеличилось: {self.__health}")

    @abstractmethod
    def attack(self):
        pass


# Класс Воин
class Warrior(Hero):
    def attack(self):
        print(f"{self.name} атакует мечом!")


# Класс Маг
class Mage(Hero):
    def attack(self):
        print(f"{self.name} использует магию!")


# Класс Ассасин
class Assassin(Hero):
    def attack(self):
        print(f"{self.name} атакует из-под тишка!")


# Создание объектов
warrior = Warrior("Танжиро", 10, 100, 20)
mage = Mage("Незуко", 15, 80, 30)
assassin = Assassin("Китана", 12, 90, 25)



heroes = [warrior, mage, assassin]

for hero in heroes:
    hero.greet()
    hero.attack()
    hero.rest()
    print()
