"""
def functionName(args):
    code
    code
"""

def f(n):
    while n:
        print(n,"MySirG")
        n-=1

f(int(input("Enter a number: ")))
# ------------------------------------

def add(x:{__add__},y):
    return x+y
print("Sum is ",add(3,6))

#--------------------------------------
# Find average
def average(*t):
    return sum(t)/len(t)

print(average(1,2,3,4,5,6))
print(average(2,3,5,6))
print(average(1,2,3,4,5,6,7,8,9))
