class Employee:

    def __init__(self, name, position, id, salary):
        self.name = name
        self.position = position
        self.id = id
        self.salary = salary
    

    def __str__(self):
        return f'My name is {self.name} and I work as {self.position}'


employee1 = Employee("Steve Jobs", 'Garbage man', 57, 0.5)

print(employee1)
print(employee1.salary)