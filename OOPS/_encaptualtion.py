#data and methods bind together in class
# __ is used for data hiding
class Person:
    def __init__(self):
        self.__age = None

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0 or age < 100:
            self.__age = age

p1 = Person()
p1.set_age(19)

print(p1.get_age())

