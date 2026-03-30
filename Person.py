class Person:
    #this is a class attribute
    species = "homo sapien"

    #This is the constructor method. It specifies how the object should be created
    def __init__(self, name, age):
        #These are attributes (specifically instance attribrutes)
        #They are variables that are part of the object
        self.name = name
        self.age = age
    
    #This is a class method. Any object based on this class will be able to use this method
    def giveName(self):
        print("My name is", self.name)
    
    #This is the method that specifies what happens when you put an object in a print
    def __str__(self):
        return f'{self.name} is {self.age} years old'
    
    
    

#this is an example of inheritance
#the Student class inherits the attributes and methods of the Person class
#We have then added another attribute as graduation year is only relevant to students
class Student(Person):
    def __init__(self, name, age, graduationYear):
        super().__init__(name, age)
        self.graduationYear = graduationYear
        self.__grade = 0
    
    def graduation(self):
        print(f'{self.name} will graduate in year {self.graduationYear}')
    
    #This is an example of an override (part of polymorphism)
    #If we did not define this method here it would use the one from the Person class
    def __str__(self):
        return f"{self.name} is {self.age} and will graduate in {self.graduationYear}"
    
    def setGrade(self, grade):
        if 0 <= grade <= 100:
            self.__grade = grade
        else:
            print("Grade must be between 0 and 100")
    
    def getGrade(self):
        return self.__grade
