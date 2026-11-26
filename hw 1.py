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