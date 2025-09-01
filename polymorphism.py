# Activity 2: Polymorphism 

class Animal:
    def move(self):
        print("The animal moves in its own way.")

class Dog(Animal):
    def move(self):
        print("Running ")

class Bird(Animal):
    def move(self):
        print("Flying ")

class Vehicle:
    def move(self):
        print("The vehicle moves somehow.")

class Car(Vehicle):
    def move(self):
        print("Driving ")

class Plane(Vehicle):
    def move(self):
        print("Flying ")

# Demonstrating Polymorphism
things = [Dog(), Bird(), Car(), Plane()]

for thing in things:
    thing.move()   # Each object calls its own version of move()
