# In python, do-while loop is not exist

#While loop Syntax
"""
while condition:
    code
    code
    code

code
"""

n=1
while n<=5:
    print(n, end=", ")
    n+=1
print("Done first")

# First 10 natural number
i=1
while i<=10:
    print(i, end=", ")
    i+=1
print("Done First 10 natural number")

# First 10 natural number in reverse order
k=10
while k<=10 and k>0:
    print(k, end=", ")
    k-=1
print("Done First 10 natural number in reverse")

#write a program to find first 10 even natural numbers
l=2
count =0;
while l%2==0 and count<10:
    print(l, end=", ")
    l+=2
    count+=1
print("first 10 even no")

#enter 3 times event no. if fails then exit
m=1;
while m<=3:
    a=int(input("Enter the no"))
    if a%2==0:
        break
    m+=1
if m==4:
    print("Game Over:EXIT")
else:
    print("Entered value is even")
print()

# 
