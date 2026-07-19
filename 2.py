from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def move(self):
        print("Animal :)")
class Blobfish(Animal):
    def move(self):
        print("I swim like micheal jordan")
class Cuttlefish(Animal):
    def move(self):
        print("i swim")
obj=Blobfish()
obje=Cuttlefish()
obj.move()
obje.move()