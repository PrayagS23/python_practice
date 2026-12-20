#1. Check if a given year is a leap year (divisible by 4, not by 100 unless also divisible by 400).
_year = int(input("Enter a year: "))
if(_year % 4 == 0 and _year % 100 != 0 or _year % 400 == 0):
    print(f"Year {_year} is leap year")
else:
    print(f"Year {_year} is not a leap year")