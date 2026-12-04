class Item:
    def __init__(self, name: str, weight: float, price: float):
        self.name = name
        self.weight = weight
        self.price = price

    def __add__(self, other):
        total_price = self.price + other.price
        total_weight = self.weight + other.weight
        set_name = f"Набор ({self.name} + {other.name})"
        return Item(set_name, total_weight, total_price)

    def __lt__(self, other):
        return self.weight < other.weight

    def __eq__(self, other):
        return self.name == other.name

    def __str__(self):
        return f"Шмот('{self.name}', вес={self.weight}, цена={self.price})"

    def __repr__(self):
        return self.__str__()

sword = Item("Меч", 3.5, 150)
shield = Item("Щит", 5.0, 120)

combo = sword + shield
print(combo)   

print(sword < shield)           
print(sword == shield)  