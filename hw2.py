class Hero:
    def __init__(self, name, lvl, hp, strength):
        self.name = name
        self.lvl = lvl
        self.hp = hp
        self.strength = strength

    def  greeting(self):
        print(f"{self.name} Привет, я {self.name}, мой уровень {self.lvl}")
    def  attack(self):
        print (f'{self.name}Наносит удар!!!')
        self.strength -= 1
    def rest(self):
        print (f'{self.name} Отыхает...')
        self.hp +=1


Tangiro = Hero('Tangiro', 998, 984, 1049)
Nezuko = Hero('Nezuko', 889, 2098, 1899)
print(Tangiro.rest())

class Warrior(Hero):
    def __init__(self, name, level, health, strength, stamina):
        super().__init__(name, level, health, strength)
        self.stamina = stamina

    def attack(self):
        print(f"{self.name}: Воин атакует мечом!")
        self.strength -= 1

class Mage(Hero):
    def __init__(self, name, level, health, strength, mana):
        super().__init__(name, level, health, strength)
        self.mana = mana

    def attack(self):
        print(f"{self.name}: Маг кастует заклинание!")

class Assassin(Hero):
    def __init__(self, name, level, health, strength, stealth):
        super().__init__(name, level, health, strength)
        self.stealth = stealth

    def attack(self):
        print(f"{self.name}: Ассасин атакует из-под тишка!")

warrior = Warrior("Артур", 5, 100, 20, 80)
mage = Mage("Мерлин", 7, 80, 30, 100)
assassin = Assassin("Тень", 6, 90, 25, 95)
heroes = [warrior, mage, assassin]

for hero in heroes:
    hero.greet()
    hero.attack()
    hero.rest()
    print()
print("=== КАМЕНЬ, НОЖНИЦЫ, БУМАГА ===")

print("Выберите героя:")
print("Warrior")
print("Mage")
print("Assassin")

choice = input("Ваш выбор: ").strip().lower()
hero_choices = {
    "warrior": warrior,
    "mage": mage,
    "assassin": assassin
}

if choice not in hero_choices:
    print("Такого героя нет!")
else:
    player = hero_choices[choice]
    enemy = random.choice(heroes)

    print(f"\nВы выбрали: {player.__class__.__name__}")
    print(f"Противник: {enemy.__class__.__name__}")


    if player.__class__ == enemy.__class__:
        print("Ничья!")

    elif (
            (isinstance(player, Warrior) and isinstance(enemy, Assassin))
            or (isinstance(player, Assassin) and isinstance(enemy, Mage))
            or (isinstance(player, Mage) and isinstance(enemy, Warrior))
    ):
        print(f"{player.__class__.__name__} победил!")

    else:
        print(f"{enemy.__class__.__name__} победил!")


