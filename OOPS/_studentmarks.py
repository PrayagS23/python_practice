class Student:
    def __init__(self, m1, m2):
        self.m1 = m1
        self.m2 = m2

s1 = Student(25,35)
s2 = Student(64,52)

if s1.m1 > s2.m1:
    print("s1")
else:
    print("s2")