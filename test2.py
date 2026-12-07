class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def myfun(self):
        print(f"Hello, my name is {self.name}")
        print(f"I'm {self.age} years old")


p1 = Person("Jun", 24)
p1.age = 25
p1.myfun()
