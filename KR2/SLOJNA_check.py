from SLOJNA import *
if __name__ == "__main__":
#Задание 3
    w = Warrior()      
    f = Fighter()    
    m = Mage()  
    print(w)   
    print(f)   
    print(m)
    print(fight(f, w)) 
#Задание 4
f = Fighter()              
boss = f + 2
print(boss)            

m = Mage()                
boss = m * 2
print(boss)           
#Задание 5
army = Army()
army.add_members(Fighter, 3)
army.add_members(Mage, 2)
army.add_members(Paladin, 1)

print(len(army))       

for warrior in army:
    print(warrior) 

print(army[0]) 

test = set()
for u in army:
        test.add(id(u))
if not (len(test) == 6):
        raise AssertionError("Модная ошибка") #Все экземпляры разные

#Задание 6
army = Army()
army.add_members(Fighter, 1)
army.add_members(Mage, 1)
army.add_members(Paladin, 1)

stronger = army + 5
for w in stronger:
    print(w)

if not (stronger[0].health == 35 and stronger[0].attack == 12):
        raise AssertionError(f"Fighter +5: HP={stronger[0].health}, ATK={stronger[0].attack}, "
                             f"ожидалось HP=35, ATK=12")
#Задание 7
#army = Army()
#army.add_members(Fighter, 1)
#army.add_members(Mage, 1)
#army.add_members(Paladin, 1)
#army.save_to_file("YA LUBLY CSV!!!!!.json")       