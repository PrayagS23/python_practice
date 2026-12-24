# set is a class. set is mutable. set is hashable. set is iterable.
#set is not a sequence, therefore indexing and slicing is not applicable to set object.
#set can not have duplicatr values.
#set doesnot guarentee to store values in the order of insertion
#Concatination S1+S2 not possible.

#How to create set object
s1={67,1,7,3,4,5,3,'hgj'}
print(s1)
#How to create empty set function
s2=set()
#s3=set(10,23,45) #-->error. atmost 1 argument can be passed

# remove duplicates form list
l1=[20,10,20,30,20,40,50,40]
l1=list(set(l1))
print(l1)

s3={8,5,1}
s4={5,1,8}
print(s3 ," and ", s4)
S4={5,5,1,8,5,1,8}
print(s3 ," and ", s4)

#Int que
s5={2,3,1,4}
print('s5',s5)
s6={2,0,-1,-2}
print('s6',s6)
print('s5>s6 is',s5>s6)

#add method
s7={1,2}
s7.add(5)
print(s7)

s8=  {1,2}
s8.add(5)
s8.add('G')
s8.add((11,22))
print(s8)
s8.update([10,20],'ABC', range(20,24,1))
print(s8)
s8.discard(10)
s8.add(69)
print(s8)
s8.remove((11, 22))
print(s8)
s8.add((13,34,45))
print(s8)


#set compression Syntax
# s10={expression for e in object}

#find vowels
s= input("Enter a string separated by comma")
s11 = (eval(e) for e in s.split(','))
print(s11)
