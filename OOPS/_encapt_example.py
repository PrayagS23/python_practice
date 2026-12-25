class Student:
    school ="KV"  #class variable

    def __init__(self):
        self.marks = 10

    def get_marks(self):   #instance method
        return self.marks

    @classmethod
    def get_school(cls):    #class method
        return Student.school

    @staticmethod
    def add(x,y):     #static method
        return x+y

s1 = Student()
s2 = Student()

print(s1.marks)
print(s2.marks)
print(s2.school)

print(s1.get_school())

print(Student.get_school())

print(Student.add(3,6))
