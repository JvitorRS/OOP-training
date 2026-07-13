class Person:

    species = "human"

    def __init__(self, name, age, favorite_color):
        self.name = name
        self.age = age
        self.favorite_color = favorite_color
        

    def birthday(self):
        new_age = self.age+1
        return new_age
    
    
person_1 = Person("Ana", 22, "Blue") 
person_2 = Person("joao", 26, "Brown")

