from datetime import date
today =date.today()

dateOfBirth = input("Please enter the date of birth")
monthOfBirth = input("Please enter the month of birth")
yearOfBirth = input("Please enter the year of birth")

yourAge = today.year - int(yearOfBirth) - ((today.month, today.day) < (int(monthOfBirth), int(dateOfBirth)))
print(yourAge)
