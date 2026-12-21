#str is a class. str is immutable, and iterable
#str is hashable. str is a sequence

#How to create str object
x="Chandrapur"
y= str(123)
add=sum([int(e) for e in y])
print(add)

s2="1a2b3c4d"
add1=sum([int(e) for e in s2 if ord(e)>= 49 and ord(e)<=58])
print(add1)

# Split and join
p1="10,20,30,21,65,45"
l1=p1.split(",")
l2=[int(e) for e in l1]
print(l2)

sp1 = [int(e) for e in input("Please enter numbers with comma separated ").split(',')]
print(sp1)