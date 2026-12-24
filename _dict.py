# dict is a class.
# dict is mutable.
# dict is not hashable.
# dict is iterable and not a sequence.
# dict can not have duplicate keys(not data value)
# indexing is not applicable to dict object.
# slicing operator is not applicable
# dict elements are pair of key-value and data-value.


#How to create dict object?
d1={101:'Rahul', 105:'Sherke'}

#empty dict object
# d1={}

d2 = dict (a=10,b=20,c=30)
print(d2)
print(d2['b'])
d2['b']={'Prayag','PS'}
print(d2)

#These are dict class attributes
# items() --> collection dict elements
# keys()  --> collection of keys only of the elements
# values() -> collection of data-values only of the dict elements.

d3=dict(a=1,b=2,c=3,d=4,e=5)
print(d3)
d4={e:e**2 for e in range(1,6)}
print(d4)

