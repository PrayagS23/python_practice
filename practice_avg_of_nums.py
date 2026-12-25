def avg(l1):
    count=0
    s=0
    for item in l1:
        count+=1
        elem =float(item)
        s=s+elem
    average_no = s/count
    return round(average_no, 4)

print(avg(input("enter the numbers separated by comma").split(",")))