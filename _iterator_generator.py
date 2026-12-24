# Iterator can be seen as a pointer to a container.
# The iterator is a abstraction, which enables the programmer to access all the elements of a container,
# without any deeper knowledge of the data structure of this container object.
#iterator is implicitly available in for loop.

t1 ={5,4,6,2,8,1,9}
it=iter(t1)

while True:
    print(next(it),end=', ')  #-->error

# Iterator object cab be obtained in two ways
# 1) using iter() class method
# 2) generator function

# Generator are special kind of function
# A generator function is defined like a normal function, but whenever it needs to generate a value
# it does so with yield keyword rather than return.

#if the body of a def contains yield, the function automatically becomes a generator function.

#even number generator

"""def evenGenerator(n):
    x=2
    while n:
        yield x
        x+=2
        n-=1
"""

