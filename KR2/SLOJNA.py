import json
#задание 1
class Warrior:
    def __init__(self):
        self._health = 30
        self.attack = 5

    @property
    def health(self):
        return self._health

    @health.setter
    def health(self, value):
        if value < 0:
            raise ValueError("ХП < 0 УУУУ") 
        self._health = value

    @property
    def is_alive(self):
        return self._health > 0

    def take_damage(self, damage):
        self._health = max(0, self._health - damage)
        # лучше так или через if?  вроде того
        #self.health -= damage
        #if self._health < 0:
        #self.health = 0
    def attack_target(self, target):
        target.take_damage(self.attack)

    # Задание 3 (строковое представление)
    def __str__(self):
        return f"{type(self).__name__}, HP: {self.health}, ATK: {self.attack}"
    
    # Задание 4
    def __add__(self, value):
        clone = type(self)()
        clone.health = self.health + value
        clone.attack = self.attack + value
        return clone

    def __mul__(self, value):
        clone = type(self)()
        clone.health = self.health * value
        clone.attack = self.attack * value
        return clone
    
    #Задание 7
    def to_dict(self):
        return {
            "type": type(self).__name__,
            "health": self.health,
            "attack": self.attack,
        }

#Задание 2

class Fighter(Warrior):
    def __init__(self):
        super().__init__()
        self.attack = 7

class Mage(Warrior):
    def __init__(self):
        super().__init__()
        self.magic = 6
    
    def take_damage(self, damage):
        reduced = max(0, damage - self.magic)
        super().take_damage(reduced)

    def attack_target(self, target):
        damage = self.attack
        if target.attack < self.magic:
            damage += self.magic
        target.take_damage(damage)

    #Задание 7
    def to_dict(self):
        data = super().to_dict()
        data["magic"] = self.magic
        return data
    
    #Задание 3
    def __str__(self):
        return f"{super().__str__()}, MAG: {self.magic}"

class Paladin(Warrior):
    def __init__(self):
        super().__init__() # сейчас подумал, а можно тут константу задать? если будет вермя вернусь и попробую по-другому
        self._health = 50
        self.attack = 6

    def attack_target(self, target):
        health_before = target.health
        super().attack_target(target)
        dealt = health_before - target.health
        self._health = min(50, self._health + dealt * 0.2)

#Задание 3(функция)
def fight(unit1, unit2):
    while True:
        unit1.attack_target(unit2)
        if not unit2.is_alive:
            return True
        unit2.attack_target(unit1)
        if not unit1.is_alive:
            return False
 
 #Задание 5
class Army:
    def __init__(self):
        self._units = []

    def add_members(self, unit_class, count):
        for _ in range(count):
            self._units.append(unit_class())

    def __iter__(self):
        for unit in self._units:
            yield unit

    def __len__(self):
        return len(self._units)

    def __getitem__(self, index):
        return self._units[index]    

    #Задание 6
    def __add__(self, value):
        new_army = Army()
        new_army._units = [unit + value for unit in self._units]
        return new_army

    def __mul__(self, value):
        new_army = Army()
        new_army._units = [unit * value for unit in self._units]
        return new_army

    #Задание 8
    @property
    def total_health(self):
        return sum(unit.health for unit in self._units)

    @property
    def total_attack(self):
        return sum(unit.attack for unit in self._units)

    @property
    def alive_members(self):
        return sum(unit.is_alive for unit in self._units)
    # Задание 7 
    def save_to_file(self, filename):
        data = [unit.to_dict() for unit in self._units]
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
