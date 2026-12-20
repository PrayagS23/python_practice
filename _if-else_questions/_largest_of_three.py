# 1. Take three numbers from the user and find the largest using if-elif-else.
_first_no=int(input("Enter first number: "))
_second_no=int(input("Enter second number: "))
_third_no=int(input("Enter third number: "))

if _first_no > _second_no and _first_no > _third_no:
    print("First number is greater than second number and third number")
elif _second_no > _first_no and _second_no > _third_no:
    print("Second number is greater than first number and third number")
else:
    print("Third number is greater than first number and second number")
