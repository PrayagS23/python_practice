# lamda exression
# lamda expression is a keyword
# lamda expression are syntactically restricted to a single expression

# lamda input:expression
# lamda a,b: a+b
# no need of def keyword

#factorial
f = lambda a: 1 if a==0 else( a*f(a-1))
print(f(5))