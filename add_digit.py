var1 = input("Please enter First No")
print(var1)
sum = int(var1[0])+int(var1[1]);
print(sum)


#round() function
var2 = input("Please enter Second No")
round_no = float(var2)
print(round(round_no, 2))

#round() will return nearest even integer
#example
var3= float(input("Please enter Third No")) #ex. 7.5 or 6.5
print(round(var3))

#closest to its 10's ex-(657, -1) = 660,(657, -2)=700, (657, -3)=1000,(657, -4)=0
var4= float(input("Please enter Third No")) #ex. 7.5 or 6.5
print(round(var4, -1))
