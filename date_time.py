from datetime import datetime
# strftime - string formate time
# Year: %Y=2026 and %y=26
# Hours: %I= 12 hours and %H= 24 hours
# Minutes: %M
# AM/PM: %p= AM/PM
#Month : %B=August and %b= Aug

dt = datetime.today()
print(dt)

d1 =dt.strftime("%d-%m-%Y and %I:%M %p");
print(d1)

d1 = dt.strftime("%B %d %Y")
print(d1)

d1 = dt.strftime("%H:%M%S")
print(d1)

d1 = dt.strftime("%d-%m-%y")
print(d1)

