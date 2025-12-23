
# convention: snake_case for variable names
print("*"*20, "Date Types", "*"*20)
# int
count = 7
print("count:", count, "type:", type(count))

# float
price = 19.99
print("price:", price, "type:", type(price))

# str
name = "Alice"
name = 'lice'
print("name:", name, "type:", type(name))

# bool
is_active = True
print("is_active:", is_active, "type:", type(is_active))

# NoneType : represent the absence of a value or a null value.
data = None
# It is not the same as 0, False, or an empty string (""). These are all distinct values with their own types
print("data:", data, "type:", type(data))


# Variable assignment and reference behavior
print("*"*20, "Variable assignment", "*"*20)
adi = "adi"
saral = "saral"
saral = adi
saral = "garbage"
print("adi:", adi, "saral:", saral)
adi = "new value"
print("adi:", adi, "saral:", saral)


# type() function to check data type
print("*"*20, "type() function", "*"*20)
var1 = 10
var2 = 10.5
var3 = "Hello World"
print(type(var1))  # <class 'int'>
print(type(var2))  # <class 'float'>
print(type(var3))  # <class 'str'>
