class Animal():
    
    def __init__(self, species, diet, name):
        self.species = species
        self.diet = diet
        self.__name = name
    
    def makeSound(self):
        print(f'{self.species} makes this sound moo')
    
    def setName(self, name):
        newName = str(name)
        self.__name = newName

    def getName(self):
        return self.__name

class Dog(Animal):

    def __init__(self, diet, name, breed):
        super().__init__("dog", diet, name)
        self.breed = breed
    
    def info(self):
        print(f'{self.getName()} is a {self.breed}')

    def makeSound(self):
        print("dogs make a bark")

class Cat(Animal):
    def __init__(self, diet, name, colour):
        super().__init__("cat", diet, name)
        self.colour = colour

    def info(self):
        print(f'{self.getName()} is {self.colour}')
    
    def makeSound(self):
        print("cats make a meow")



dog = Dog("omnivores", "Rex", "Labrador")
cat = Cat("carnivore", "Max", "orange")
cow = Animal("cow", "herbivore", "Daisy", )
#cow.makeSound()
#cat.makeSound()
cat.setName("Skittles")
cat.info()
#dog.makeSound()
#dog.info()