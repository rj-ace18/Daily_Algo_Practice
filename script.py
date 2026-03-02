class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
        self.hunger = 5

    def bark(self):
        print(f"{self.name} is barking.")

    def eat(self):
        self.hunger -= 1
        print(f"{self.name} just ate. His hunger level is now {self.hunger}.")


east = Dog("Stuart", "Terrier")
west = Dog("Clinkz", "Golden Retriever" )
east.bark()
west.eat()
