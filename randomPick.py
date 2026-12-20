import random

arr1 = input("Enter the names separated by comma:")
splittedArr = arr1.lower().split(", ")
print(splittedArr)

length = len(splittedArr)
random_pick = random.randint(0, length-1)
print(splittedArr[random_pick])
