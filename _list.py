"""
*class is a group of variables and functions
*These variables and function are called attributes.

List is a class. List is an iterable sequence.
It is mutable and growable.It can store heterogeneous data.
List elements are indexed.

l1 = []
l2=[10,20,30,'abc', 32.5]

Built in methods
len(), min(), max(), sum(), sorted()

list object methods
append(), insert(), remove(), pop(), sort(), reverse()
"""
l2=[10,20,30,'abc', 32.5]
print(type(l2))
for items in l2:
    print(items, end=", ")

#How to delete an element from the list
del l2[1]
print(l2)

# How to edit an element an list
l2[2]='coal'
print(l2)

#add values to list
# append() and insert()  --> both are attribute of list class

l2.append('winter')
print(l2)
l2.insert(40, 'inserted')
print(l2)

#Packing and Unpacking
# number of variables in left hand side must be same as the number of elements in the list
l1=[11,12,15]
a,b,c = l1   #unpacking

a=50
b=6
c=10
l5=[b,a,c] # packing
print(min(l5))
print(sorted(l5))

#list() method
#list() method can take at most one argument which must be itearble
x=[3,5,7,8,4,2,5]
x.sort()
print(x)

#list Comprehension
# [expression for variable in iterable]
li1=[x*3 for x in range(10)]
print(li1)