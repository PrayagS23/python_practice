#range is a class and it is immutable sequence
#range can contains only int type values
#range contains sequence of integers with common difference (Arithmetic Progression)

#Syntax
#r = range(beg, end, step)
#r = range(end)  beg-->0 by default
#r = range(beg, end)   -->step =1 by default

r = range(1,10,2)

#first 10 natural number
nat_num = range(1, int(input("Enter a number ")))
print(*nat_num)


#first 10 natural number square
nat_num1 = range(1, int(input("Enter a number ")))
for items in nat_num1:
    print(items**2, end=", ")
print()

#first 10 natural number square in reverse order
nat_num2 = range(int(input("Enter a number ")),0, -1)
for items in nat_num2:
    print(items**2, end=", ")

