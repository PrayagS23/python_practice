#function calling itself is called recursion
#in recursion problem is solved in terms of problem itself
#Each time recursion function call to itself for little simpler version of the original problem.

#write a recursive function to calculate sum of n natural number

def sum_n(n):
    if(n==1): return 1
    s = n+sum_n(n-1)
    return s

print(sum_n(3))

#How to approach recursive function
# 1) def sum_n(n)          add(n)  1+2+3+...+n
#     assume that sum is already predefined function
# 2) Recursive case        n+add(n-1) 1+2+3+...+(n-1)
# 3) Base case             n==1 return

#WAF to calclate sum of square of first n natural number

def sqr_sum(n):
    if(n==1): return n**2
    s = n**2+sqr_sum(n-1)
    return s
print(sqr_sum(3))

#WAF to print first n natural numbers

def first_naat_no(n):
    if(n>0):
        first_naat_no(n-1)
        print(n)
print(first_naat_no(4))

#factorial
def fact(n):
    if (n==0): return 1
    f= n*fact(n-1)
    return f

print(fact(5))