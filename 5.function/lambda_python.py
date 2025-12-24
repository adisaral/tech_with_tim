# lambda x:x+5*x [anonymous function] : PEP 8 recommends using a def statement instead of assigning a lambda expression

def x(x): return x+5*x


print(x(5))
