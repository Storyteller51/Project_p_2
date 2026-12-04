class Employee:
    company_name = "TechCorp"
    
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary
    
    def give_raise(self, percent):
        self.salary += self.salary * percent / 100
        return self.salary
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            name=data["name"],
            position=data["position"],
            salary=data["salary"]
        )
    
    @staticmethod
    def calculate_tax(salary):
        return salary * 0.13
    
    def __str__(self):
        return (f"{self.name} — {self.position}, зарплата: {self.salary:.2f} "
                f"(компания: {self.company_name})")


emp1 = Employee("Женя", "Манагер", 5000)
print(emp1)    
emp1.give_raise(10)
print(f"Повысили на: {emp1}")

data = {"name": "Анна", "position": "Разработчик", "salary": 3000}
emp2 = Employee.from_dict(data)
print(emp2)

tax = Employee.calculate_tax(emp2.salary)
print(f"Налог с зарплаты {emp2.name}: {tax:.2f}")