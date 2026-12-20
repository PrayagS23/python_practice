import keyword
import random

print(keyword.kwlist)
side = random.randint(1,100)
print(side)

year = int(input("Enter a year: "))

if(year % 4==0 and year % 100!=0 or year % 400==0):
    print(f"year {year} is Leap year")
else:
    print(f"year {year} is not Leap year")