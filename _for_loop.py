#for loop only workson iterables
"""for variables in iterable:
        code
        code
"""

""" Iterable: An iterable object is something that contains a countable number of values.
You can traverse through all the values from beginning to the end.

In Python, an iterator is an object which implements the iteartor protocol, 
which consist of methods __iter__() and __next__()

Various Iterables:
range, list, tuple, str, bytes, bytearray, set, frozenset, dict 
"""

x= input("Enter a string: ")
count=0
for items in x:
    if items == "a":
        count+=1
print("a=", count)

#Program to find vowels
str=input("Enter a string: ")
count2 = 0
y = str.lower()
for items in y:
    if items == "a" or items == "e" or items == "i" or items == "o" or items == "u":
        count2+=1
print("vowels in string is = ", count2)


