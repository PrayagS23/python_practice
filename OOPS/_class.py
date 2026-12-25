# Object
# knows something - attributes
# does something - methods (function)


class Computer:
    def __init__(self, cpu, ram):
        self.cpu = cpu
        self.ram = ram

    def show(self):
        print(f"{self.cpu}," " , {self.ram}")

com1 =Computer("i9",8)

com2 =Computer("i10",34)

print(com1.cpu)
print(com2.cpu)

com1.show()  # Computer.show(com1)
com2.show()  # Computer.show(com2)