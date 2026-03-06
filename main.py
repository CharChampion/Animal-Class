# Write a program to implement abstraction on animal class (base class).
# The abstract method will be move that is for displaying what subclasses can do.

from abc import ABC, abstractmethod

class Animal(ABC):
    def display(self):
        pass

class Lion(Animal):
    def display(self):
        print("Lion")

obj = Lion()
obj.display()