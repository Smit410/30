from abc import ABC
class Base(ABC):
    def abstract_method(self):
        pass
    def display(self, x):
        print("Value passed to me is: ",x)
class Child(Base):
    def abstract_method(self):
        print("i am in abstract method")
obj=Child()
obj.abstract_method()
obj.display(int(input("number NOW!!!!!!!!!!!!!!!!!!!!!: ")))