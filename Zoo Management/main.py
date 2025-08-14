class Animal:
    def __init__(self,name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def __str__(self):
        return f"Name: {self.name}, Species:{self.species}, Age: {self.age}"

class Mammal(Animal):
    def __init__(self,name, species, age, is_carnivore):
        self.is_carnivore = is_carnivore
        super().__init__(name, species, age)

    def diet(self):
        if self.is_carnivore:
            return "Carnivore"
        return "Herbivore"

class Bird(Animal):
    def __init__(self,name, species, age, can_fly):
        super().__init__(name, species, age)
        self.can_fly = can_fly

    def flight_ability(self):
        if self.can_fly:
            return f"The bird {self.name} can fly"
        return f"The bird {self.name} cannot fly"

class Zoo:
    def __init__(self,name):
        self.name = name
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def remove_animal(self,animal):
        if animal in self.animals:
            self.animals.remove(animal)

    def list_animals_by_species(self, species):
        result = []
        for animal in self.animals:
            if animal.species == species:
                result.append(animal)
        return result

    def __str__(self):
        return f"Zoo: {self.name}, Animals: {[animal.name for animal in self.animals]}"

    # Example Usage
zoo = Zoo("National Zoo")
mammal1 = Mammal("Lion", "Panthera leo", 5, True)
bird1 = Bird("Parrot", "Psittaciformes", 2, True)
zoo.add_animal(mammal1)
zoo.add_animal(bird1)
print(zoo)
print([str(animal) for animal in zoo.list_animals_by_species("Psittaciformes")])