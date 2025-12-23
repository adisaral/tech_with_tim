
# Arithmetic Operators in Python
print("*"*20, "Arithmetic Operators", "*"*20)
x = 9
y = 3
print("Addition:", x + y)
print("Subtraction:", x - y)
print("Multiplication:", x * y)
print("Division:", x / y)  # float division
print("Floor Division:", x // y)  # integer division
print("Modulus:", x % y)
print("Exponentiation:", x ** y)


# data type on left and right of operator should be compatible otherwise, it will raise TypeError
# Example:
a = 5       # int
b = 2.5     # float
c = "3"     # str
print("Addition (int + float):", a + b)  # valid
# print("Addition (int + str):", a + c)  # invalid, raises TypeError
print("String Concatenation:", "Hello, " + "World!")  # valid
print("String Repetition:", "Hi! " * 3)  # valid
# Mixing str with int/float in arithmetic operations is invalid and will raise TypeError
# Example:
# print("Invalid Operation:", "Age: " + 5)  # invalid, raises TypeError


# BEDMAS/BODMAS operator precedence
print("*"*20, "Operator Precedence", "*"*20)
result1 = 3 + 4 * 2  # multiplication first
result2 = (3 + 4) * 2  # parentheses first
print("Result without parentheses:", result1)
print("Result with parentheses:", result2)


# Conditional operators
print("*"*20, "Conditional Operators", "*"*20)
p = 10
q = 20
print("Equal:", p == q)
print("Not Equal:", p != q)
print("Greater Than:", p > q)
print("Less Than:", p < q)
print("Greater Than or Equal To:", p >= q)
print("Less Than or Equal To:", p <= q)

# Logical operators - and , or , not | short-circuit evaluation
print("*"*20, "Logical Operators", "*"*20)
check1 = True or False
print("check1:", check1)
