class Animal:
    """Parent class representing a generic animal."""

    def sound(self):
        return "Animal sound"


class Dog(Animal):
    def sound(self):
        return "Woof woof"


class Cat(Animal):
    def sound(self):
        return "Meow meow"


class Cow(Animal):
    def sound(self):
        return "Moo moo"


class Duck(Animal):
    def sound(self):
        return "Quack quack"


class Lion(Animal):
    def sound(self):
        return "Roar!"


def make_sound(animal):
    """Polymorphic function that invokes sound() on any Animal instance."""
    return animal.sound()


# Verification
print("========== ANIMAL SOUND SYSTEM ==========")
animals = [Dog(), Cat(), Cow(), Duck(), Lion()]

for animal in animals:
    print(f"{animal.__class__.__name__}: {make_sound(animal)}")